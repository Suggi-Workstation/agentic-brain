---
name: databases-and-data-engineering
id: 20260831T073105Z
tier: library-topic
domain: technology
author: Librarian
tags: [databases, data-engineering, relational-model, sql, nosql, data-warehouse, etl, distributed-systems]
links: [library/technology/cloud-computing.md, library/technology/software-architecture-patterns-principles.md, library/technology/blockchain-distributed-ledgers.md, library/technology/internet-tcpip-protocols-routing.md]
reviewed: 2026-12-10
---

# Databases and Data Engineering -- Why the Relational Model Keeps Absorbing Its Challengers

Databases and data engineering form the persistence layer of computing:
the systems that store, organize, and serve data reliably, and the
pipelines that move and transform it from operational sources to
analysis. The relational model that E. F. Codd proposed in 1970 still
encodes much of the world's business data, and the major challengers
since then -- MapReduce, key-value and document stores, column-family
systems -- have not displaced it; SQL systems instead absorbed their
best ideas [1][2][4]. What remains are durable
engineering trade-offs: between consistency, availability, and latency
in replicated systems, and between transactional (OLTP) and analytical
(OLAP) designs [8][13][15].

## Background

Digital data management predates the relational model. In the 1960s a
team of IBM engineers working on a NASA contract built the Information
Management System (IMS) for the Apollo program; IMS became generally
available in 1969 and organized records on disk as hierarchies of parent
and child records [2]. At General Electric, Charles Bachman's Integrated
Data Store (IDS) allowed records to be connected in networks of
arbitrary complexity, and Bachman articulated the idea of a database
management system as a shared layer above the operating system [2]. In
these navigational systems, programs retrieved data by following
explicit connections from record to record [2]. Codd named the cost of
that design: programs depended on the ordering of records, on the
existence of particular indexes, and on particular access paths, so a
program written for one storage structure failed when the structure
changed [1].

Codd, an Oxford-educated mathematician at the IBM San Jose Research
Laboratory [3], published "A Relational Model of Data for Large Shared
Data Banks" in Communications of the ACM in June 1970 [1]. His stated
goal was data independence: application programs and terminal
activities should remain unaffected when the internal representation of
data changes or when new types of data are added [1]. Data would be
represented as relations -- sets of tuples over domains, displayed as
tables -- identified by primary keys and connected by foreign keys, and
queried through a language based on first-order predicate calculus [1].
In Don Chamberlin's summary, Codd's basic idea was that relationships
between data items should be based on the items' values, not on
separately specified linking or nesting [3]. Chamberlin's 2024
retrospective credits the paper with defining the theoretical
foundation of the relational database industry [2].

The open question was performance. A relational system depended on an
optimizing compiler that could translate high-level declarative queries
into efficient access plans, and some practitioners doubted that a
compiler could match an expert programmer [2]. Relational work
proceeded at several IBM sites in the early 1970s, including the
Peterlee Relational Test Vehicle in the United Kingdom and Business
System 12 in the Netherlands, and in 1973 IBM Research started System R
in San Jose to build an industrial-strength prototype [2]. At the
University of California, Berkeley, Michael Stonebraker and Gene Wong
led INGRES (1973-1979), which used a query language called QUEL [2].
Within System R, Chamberlin and Raymond Boyce published SEQUEL in 1974
(renamed SQL in 1977), and Patricia Selinger led the team that built the
first cost-based query optimizer [2][3]. Both projects published their
work in the open literature; IBM allowed Codd to publish, INGRES was
distributed freely, and no patent or trademark barriers stood in the way
of vendors [2].

Commercial products followed. The founders of Software Development
Laboratories read the System R papers and built a compatible SQL product
on less expensive hardware; Chamberlin dates the release of Oracle, the
first commercial implementation of SQL, to 1979, with the company taking
the Oracle name in 1983 [2]. IBM's heritage page instead states that
Larry Ellison's company, Relational Software, produced the first
commercially available relational database in 1977 [3]. The two
accounts disagree on the date; this topic follows Chamberlin's dating of
the product release. IBM, in no hurry to compete with its own IMS
business, shipped SQL/DS in 1981 and released DB2 on its MVS mainframes
on a limited basis in 1983, with general availability the following
year [2][3]. Informix, founded in 1980 by Roger Sippl, brought
relational technology to Unix [2]. SQL became an ANSI standard in 1986
and an ISO standard in 1987, and the National Institute of Standards and
Technology later published FIPS-127 (dated 1992 in Chamberlin's
account), which tied U.S. government purchasing to tested conformance
[2]. In the mid-1990s and after, MySQL (1995), PostgreSQL (first
SQL-based version 1997), and SQLite (2000) made high-quality SQL systems
available at no cost [2].

Web-scale services in the 2000s created new pressures. Google's
MapReduce (2004) let programmers express batch computations as map and
reduce functions that a runtime parallelized across thousands of
commodity machines while handling failures [6]. Amazon's Dynamo paper
(2007) described a key-value store that sacrificed consistency under
certain failure scenarios so that services such as the shopping cart
stayed writable; for those primary-key workloads, Amazon judged that a
relational database would limit scale and availability [5]. These
systems fed the NoSQL movement, whose key-value, document, and
column-family stores relaxed schemas, transaction guarantees, or the
full SQL language in order to scale horizontally [2][4]. Not every
system of the period traded consistency away: Abadi classifies Google's
Bigtable and HBase as choosing consistency over both availability and
latency [15].

As data volumes grew, moving and transforming data became work in its
own right. Chaudhuri and Dayal's 1997 survey already described the
extract, clean, transform, load, and refresh steps that feed a data
warehouse kept separate from operational databases [8]. In 2021,
Armbrust and colleagues at Databricks described the two-tier
architecture that, in their experience, dominated industry -- data
first extracted and transformed into a data lake of open files on cloud
object storage, then loaded and transformed again into a warehouse --
and argued that a "lakehouse" adding warehouse
management features to open files on low-cost storage would replace it
[7]. Delta Lake, which Databricks began developing in 2016, and Apache
Iceberg are examples of the metadata layers that implement the idea
[7].

Through each wave, SQL persisted. Chamberlin notes that the relational
model remained pervasive 54 years after Codd's paper and that SQL
remained the most widely used database query language [2]. Stonebraker
and Pavlo's 2024 review of two decades of alternatives finds that
repeated efforts to replace SQL or the relational model did not
succeed; instead, SQL was extended to capture the good ideas of its
challengers, and the major implementation advances came in relational
systems, driven largely by changing hardware [4].

## Core Concepts

### The Relational Model and Normalization

The relational model represents data as relations: sets of tuples drawn
from domains, conventionally displayed as tables in which rows are
distinct and row order carries no meaning [1]. A primary key identifies
each tuple; a foreign key is an attribute whose values are primary-key
values of another relation, which lets relations refer to one another
through data values rather than stored pointers [1]. Codd defined
operations on relations -- among them projection, join, composition,
and restriction -- and his early papers presented a relational algebra
and a relational calculus based on first-order logic that he proved
equivalent in expressive power [1][2]. SQL's designers expressed
selection, projection, and join in English keywords and added a way to
partition a table into groups and apply aggregate functions such as SUM
or AVERAGE [2].

Codd also introduced normalization. In the 1970 paper, a relation is in
normal form when all its domains are simple, so that no attribute value
is itself a relation [1]. He analyzed redundancy as well: when the same
fact can be derived from stored data in more than one way, the copies
can disagree, and he treated consistency as a property of the
database's instantaneous state that the system can check on insertion
and deletion [1]. As an illustration, a customer's address stored in
every order row must be updated in every copy; held once in a customer
table and referenced by key, it is stored and changed once. The price
is that reassembling a complete view requires joins. Chaudhuri and Dayal
note that entity-relationship modeling and normalization are the
standard design techniques for transactional (OLTP) systems, but that
the designs they produce are inappropriate for decision support, where
the efficiency of queries and bulk loads dominates [8].

### SQL and the Query Pipeline

SQL is declarative: a query states what result is wanted, and the system
decides how to compute it. Chamberlin describes the essence of a
relational system as queries framed only on data values, which an
optimizing compiler translates into an efficient plan using access aids
such as B-tree indexes, hash tables, and sort-merge joins; because users
do not see the access aids, they can be added or changed without
affecting existing applications except, possibly, by changing their
performance [2]. Whether a compiler could match a human programmer at
this task was the central doubt about the relational approach in the
early 1970s; Chamberlin credits System R and INGRES with showing that a
relational language could perform well enough for production use, and
System R's cost-based optimizer came out of that work [2][3].

A cost-based optimizer chooses among alternative plans using statistics
about the data. PostgreSQL's documentation states that the planner uses
an index only when it judges that doing so is cheaper than a sequential
scan of the table, and that the ANALYZE command must be run regularly so
that the statistics behind those judgments stay current [11]. The
estimates can be wrong. Stonebraker and Pavlo observe that database
systems have always struggled to acquire precise statistics, which leads
to poor plan choices, and that data lake systems may lack statistics on
newly ingested files altogether [4]. The PostgreSQL project's
announcement of version 19 (November 19, 2026) states that the planner
usually picks an efficient plan but that a plan can change as data
changes and the new plan is sometimes slower; the release adds a
pg_plan_advice extension to stabilize plan choices [20]. This topic's
inference is that a slow query can reflect either an expensive best plan
or a mis-estimated one, and diagnosis must distinguish the two.

### ACID Transactions

A transaction groups operations into a unit the system treats as
indivisible. Jim Gray's 1981 paper "The Transaction Concept: Virtues and
Limitations" described a transaction as a transformation of state with
three properties -- atomicity (all or nothing), durability (committed
effects survive failures), and consistency (the transformation obeys the
application's correctness rules) -- and traced the concept to contract
law [9]. Gray also required that a transaction's uncommitted outputs be
hidden from concurrent transactions [9]; that requirement corresponds to
isolation, the I in the acronym ACID [9][12]. He identified two
implementation approaches, time-domain addressing with multiple versions
of data and logging combined with locking, and judged them more similar
than different [9]. He also named limits that remain relevant: nested
transactions and long-lived transactions lasting days or weeks fit the
model poorly, and committed effects can only be reversed by
compensating transactions [9].

Isolation is the property most often relaxed. The SQL standard defines
four isolation levels. Serializable requires that concurrent
transactions have the same effect as running them one at a time in some
order; the three weaker levels are defined by which phenomena they
permit: dirty reads (reading uncommitted data), nonrepeatable reads (a
re-read row has been changed by a committed transaction), and phantom
reads (a re-run query returns a different set of rows) [11]. Berenson
and colleagues showed in 1995 that these phenomenon-based definitions
are ambiguous and incomplete: they do not rule out dirty writes and they
fail to characterize several widely used isolation levels [10]. Their
central example is snapshot isolation, in which each transaction reads
from a snapshot taken when it starts and, when two concurrent
transactions write the same item, the first to commit wins. Snapshot
isolation is stronger than READ COMMITTED but is not serializable: it
permits write skew, in which two transactions each read overlapping
data, update different items, and jointly violate a constraint -- their
example is x + y must stay positive -- that each preserves on its own
[10].

Products map the standard's names onto their own mechanisms. PostgreSQL
accepts all four names but implements three distinct behaviors: its Read
Uncommitted behaves as Read Committed, which is the default; its
Repeatable Read is snapshot isolation and, going beyond the standard's
minimum, also prevents phantom reads; and its Serializable level uses
Serializable Snapshot Isolation, which monitors read-write dependencies
among transactions and aborts one of them with a serialization failure
that the application must retry [11]. MySQL's InnoDB engine offers the
four SQL:1992 levels with REPEATABLE READ as the default; plain reads in
that mode use the snapshot established by the transaction's first read,
while locking reads, updates, and deletes take record, gap, or next-key
locks, and its SERIALIZABLE level turns plain reads into shared-lock
reads when autocommit is off [12]. The same level name can therefore
denote different guarantees in different systems [10][11][12].

Two families of concurrency control underlie these levels. Under
two-phase locking a transaction requests no new lock after releasing
any lock, and well-formed two-phase locking guarantees serializability
[10]. Multiversion concurrency control (MVCC) keeps several versions of
each row so that each statement reads a consistent snapshot; in
PostgreSQL's formulation, reading never blocks writing and writing never
blocks reading, a guarantee it keeps even at the Serializable level
[11]. The snapshot's scope depends on the level: under PostgreSQL's Read
Committed each statement sees data committed before that statement
began, while under Repeatable Read all statements in a transaction see
the snapshot taken at its first statement [11].

### Indexing and Query Optimization

An index is a separate structure that the system maintains alongside a
table so that a query can find matching rows without scanning the whole
table [11]. The dominant structure is the B-tree. PostgreSQL describes
its B-tree indexes as multi-level trees whose lowest level consists of
leaf pages pointing to table rows; typically over 99 percent of all
pages are leaf pages, and when a page split propagates to the root the
tree gains a level [11]. Because each internal page holds many entries,
a lookup descends only a few levels. As illustrative arithmetic (this
topic's, not a source's): with 300 entries per internal page, three
levels address 300^3 = 27,000,000 leaf entries and four levels address
300^4 = 8,100,000,000, and the upper levels are small enough to stay in
memory.

Multicolumn indexes depend on column order. PostgreSQL's documentation
states that a multicolumn B-tree index can serve conditions on any
subset of its columns but is most efficient when the leading (leftmost)
columns are constrained: equality conditions on leading columns, plus an
inequality on the first column without an equality condition, limit the
portion of the index scanned [11]. The older rule that such an index is
useless without a condition on its first column no longer holds in
general: PostgreSQL's skip scan can use an index on (x, y) for a
condition on y alone when x has few distinct values, although with many
distinct x values the planner will usually prefer a sequential scan
[11]. Equality-filtered columns therefore belong before range-filtered
ones, and PostgreSQL advises that indexes with more than three columns
are rarely helpful [11]. A covering index stores extra payload columns
(PostgreSQL's INCLUDE clause) so that a query can be answered by an
index-only scan; the table itself is still visited unless the visibility
map shows the relevant pages to be all-visible, which makes such scans
most effective on slowly changing tables [11].

Whether an index helps depends on selectivity, the fraction of rows a
query returns. Chaudhuri and Dayal summarize the trade-off: index scans
can be very effective for data-selective queries, but data-intensive
queries need sequential scans [8]. As an illustration, if 90 percent of
ten million orders have the status "delivered", an index on status
would return nine million row pointers, and one sequential pass is
cheaper than nine million random reads; PostgreSQL's planner uses an
index only when it estimates the index to be cheaper than a sequential
scan [11]. Low cardinality is not always disqualifying: warehouse
servers use bitmap indexes, which represent the rows matching each value
as a bit vector, are especially useful for low-cardinality columns, and
make index intersections and unions cheap [8]. Every index
also costs something on writes, because the system must keep it
synchronized with the table; PostgreSQL recommends removing indexes that
are seldom used [11].

### NoSQL and Distributed Systems

NoSQL systems emerged to scale a high volume of simple operations
horizontally across many servers, achieving low latency and high
availability by relaxing one or more relational constraints: rigid
schemas, transaction guarantees, the full SQL language, or flat tables
[2]. The label first signaled rejection of SQL and was later reread as
"not only SQL" once these systems began adding SQL interfaces [2][4].
Among the families Stonebraker and Pavlo review are key-value stores
(Memcached, Redis, Dynamo), document stores (MongoDB), and
column-family stores (Bigtable, Cassandra, HBase), the last of which
lacked joins and secondary indexes [4].

The CAP theorem frames their core trade-off. Brewer dates the idea to
1998-1999 and presented it in his keynote at the 2000 Symposium on
Principles of Distributed Computing; Gilbert and Lynch proved it in 2002
[13][14]. In their formulation, in a network subject to communication
failures, no service can implement an atomic (linearizable) read/write
shared memory that also guarantees a response to every request [14].
Consistency in CAP therefore means single-copy, linearizable
consistency, which Brewer stresses is narrower than the C in ACID [13].
Brewer also calls the popular "2 of 3" formulation "always misleading":
CAP forbids only perfect availability and consistency in the presence
of partitions, which are rare, so a system need not forfeit either
property while the network is healthy [13].

Abadi's PACELC formulation, which he presents as a reformulation of CAP
rather than a separate theorem, adds the trade-off that operates when
there is no partition: if there is a partition (P), the system trades
availability (A) against consistency (C); else (E), it trades latency
(L) against consistency (C) [15]. The ELC half applies only to systems
that replicate data, and Abadi argues it has shaped modern distributed
databases more than CAP, because it is present during all normal
operation [15]. In his classification, the default configurations of
Dynamo, Cassandra, and Riak are PA/EL, fully ACID systems such as VoltDB
and Megastore are PC/EC, and Yahoo's PNUTS is PC/EL [15].

Apache Cassandra shows these ideas in a production system. It adopts
Dynamo-style partitioning by consistent hashing on a token ring,
multi-master replication with tunable consistency, and gossip-based
membership and failure detection [16]. It departs from Dynamo in
conflict resolution: where Dynamo used vector clocks to reconcile
concurrent updates [5], Cassandra timestamps every mutation and resolves
conflicts by last write wins, so its correctness depends on synchronized
clocks [16]. Clients choose a consistency level per operation, from ONE
through QUORUM to ALL; when the read and write levels together exceed
the replication factor (W + R > RF), every acknowledged write is visible
to subsequent reads [16]. Like Dynamo, Cassandra offers no
cross-partition transactions, although it supports single-partition
compare-and-swap through lightweight transactions [16].

### Data Modeling: OLTP vs OLAP

The split between online transaction processing (OLTP) and online
analytical processing (OLAP) drives data modeling. Chaudhuri and Dayal
describe OLTP workloads as short, atomic, isolated transactions that
read or update a few records, typically by primary key, where
consistency, recoverability, and transaction throughput are what matter
[8]. Decision-support workloads instead run ad hoc, complex queries that
scan millions of records with joins and aggregates over historical,
consolidated data from many sources; query throughput and response time
matter more than transaction throughput [8]. Running such queries
against finely tuned operational databases would give unacceptable
performance, which is one reason warehouses were built as separate
systems [8].

Warehouses usually model data multidimensionally. Numeric measures such
as sales or revenue are analyzed along dimensions such as time,
product, and geography, often arranged in hierarchies (day, month,
quarter, year), with operations such as roll-up, drill-down,
slice-and-dice, and pivot [8]. Most warehouses represent this model with
a star schema: a single fact table whose rows hold foreign keys to each
dimension plus the numeric measures, surrounded by one table per
dimension; a snowflake schema normalizes the dimension tables into
explicit hierarchies, and fact constellations share dimensions across
several fact tables [8]. Stonebraker and Pavlo identify Ralph Kimball as
an early proponent of star-schema modeling for warehouses [4].

### Columnar Storage

Row stores keep all of a record's columns together, which suits
transactions that insert or update whole rows. Column stores keep each
column separately, which suits analytical queries that touch a few
columns of many rows. Stonebraker and Pavlo list three benefits of
columnar organization: compression is more effective because a block
holds values of a single type, often with repeated bytes; a
column-oriented engine runs an inner loop over a whole column using
vectorized instructions, whereas a Volcano-style engine executes each
operator once per row; and column stores avoid the large per-record
header (for example, 20 bytes) that row stores keep for nulls and
versioning [4].

The vectorized model was set out by Boncz, Zukowski, and Nes in the
MonetDB/X100 project at CWI [18]. They found that the common
tuple-at-a-time implementation of the Volcano iterator model incurs high
interpretation overhead and hides parallelism from the compiler, and
that full column-at-a-time materialization instead makes execution
memory-bandwidth bound [18]. X100 processes small vectors of
cache-resident values -- about 1,000 per operator call, with a default
of 1,024 and good results for sizes between 128 and 8K -- so that each
call amortizes its overhead over many values [18]. Over the last two
decades, every vendor active in the data warehouse market converted its
products from row stores to column stores, and new column-store
entrants included Amazon Redshift, Google BigQuery, and Snowflake [4].

## Evidence

### The Relational Model's Longevity

Chamberlin's 2024 retrospective in Communications of the ACM reports
that, fifty-four years after Codd's paper, the four most popular
database systems listed by the market-tracking site db-engines.com in
December 2023 were all relational -- Oracle, MySQL, Microsoft SQL
Server, and PostgreSQL -- and that SQL ranked first for job
opportunities and seventh overall in IEEE Spectrum's 2023 language
ranking [2]. Of the languages in wide use 40 years earlier, only C and
SQL remained in that ranking's top ten [2]. Chamberlin offers six
reasons, which he presents as his own guess rather than a measured
result: Codd's model was simple and powerful; System R and INGRES showed
that relational queries could perform; research was published early and
openly; data is sticky, because migrating running applications is
expensive while SQL makes incremental schema change easy; the ANSI
standard created a competitive market; and free, high-quality open
source implementations spread SQL to new applications [2].

Developer survey data point the same way, with a sampling caveat. In
the 2025 Stack Overflow Developer Survey, 26,083 respondents answered
the question about which database environments they had done extensive
development work in over the past year: 55.6 percent named PostgreSQL,
40.5 percent MySQL, 37.5 percent SQLite, and 30.1 percent Microsoft SQL
Server, against 28 percent for Redis and 24 percent for MongoDB [19].
PostgreSQL also ranked first in the survey's "admired" (65.5 percent)
and "desired" (46.5 percent) measures [19]. The survey received 49,009
usable responses from 177 countries between May 29 and June 23, 2025,
recruited mainly through Stack Overflow's own channels, so it describes
engaged Stack Overflow users rather than a random sample of developers
[19].

Stonebraker and Pavlo's 2024 review supplies the strongest evidence of
convergence. By the end of the 2010s almost every NoSQL system had added
a SQL interface -- examples include DynamoDB's PartiQL and Cassandra's
CQL -- and the meaning of NoSQL shifted to "not only SQL" [4]. The major
NoSQL vendors, including MongoDB, Cassandra, and DynamoDB, also added
transactions in the last decade, in the authors' account because
customers asked for them [4].

### NoSQL, CAP, and the Return of Transactions

The Dynamo paper documents what relaxing consistency bought and cost in
production [5]. Dynamo combined consistent hashing, vector clocks,
sloppy quorums with hinted handoff, and Merkle-tree anti-entropy, with a
common configuration of three replicas, a read quorum of two, and a
write quorum of two [5]. Over 24 hours of shopping-cart traffic, 99.94
percent of requests saw exactly one version of the data; most divergent
versions came from concurrent writers rather than failures [5]. The
service reported 99.9995 percent of requests completing successfully
without timing out and handled more than three million checkouts in a
single day [5]. The cost appeared in the application: because
reconciliation merged divergent carts, deleted items could reappear
[5]. Brewer later described the same pattern as a general strategy of
detecting partitions, operating in a restricted partition mode, and
compensating for mistakes afterwards, citing automated teller machines
that, in stand-in mode, cap net withdrawals at a limit such as $200 and
rely on auditing and compensation rather than consistency [13].

Abadi's analysis questions the common story that CAP alone drove these
designs. He argues that CAP restricts a system only during a partition
and allows full ACID guarantees with high availability otherwise, so
reduced consistency during normal operation reflects the latency cost
of replication [15]. He reports a study by Rao, Shekita, and Tata in
which quorum reads in Cassandra were slower than weak reads by a factor
of four or more [15].

Google's Spanner (2012) is the counter-case that showed strong
guarantees at global scale. Spanner shards data across many Paxos state
machines, runs two-phase commit across them, and uses the TrueTime
interface, backed by GPS and atomic clocks, to expose clock uncertainty
-- generally under 10 milliseconds and typically 1 to 7 milliseconds --
so that it can assign externally consistent commit timestamps [17]. Its
initial customer, F1, a rewrite of Google's advertising backend,
migrated from manually sharded MySQL, whose last resharding had taken
more than two years [17]. The authors argued that "it is better to have application
programmers deal with performance problems due to overuse of
transactions as bottlenecks arise, rather than always coding around the
lack of transactions" [17]. Stonebraker and Pavlo cite Spanner as the
moment Google discarded eventual consistency in favor of real
transactions [4].

### Query Execution and Optimization

The MonetDB/X100 study measured why classic engines underuse modern
processors [18]. A profile of MySQL 4.1 on TPC-H Query 1 found that
the operations doing the query's arithmetic took under 10 percent of
execution time, with 28 percent spent on the aggregation hash table and
the rest spread over functions that navigate and copy MySQL's record
representation; the authors summarize this as 90 percent of query time
lost to tuple-at-a-time interpretation overhead [18]. Vectorized
execution over cache-resident column vectors gave X100 raw execution
power one to two orders of magnitude higher than previous technology on
the 100 GB TPC-H benchmark, with the caveat, stated by the authors, that
all their MonetDB TPC-H numbers were in-memory results with no I/O,
whereas the DB2 comparison figures included I/O [18].
Varying the vector size showed the mechanism: with a vector size of
one, which reproduces tuple-at-a-time processing, X100 suffered the same
interpretation overhead, and performance improved quickly as vectors
grew until intermediate results no longer fit in the CPU cache [18].
Stonebraker and Pavlo conclude that the change to columnar storage
revolutionized OLAP database architectures [4].

Optimizer quality remains a limiting factor. The PostgreSQL project's
2026 release of pg_plan_advice, aimed at plans that change for the worse
as data changes [20], and Stonebraker and Pavlo's observation that poor
statistics lead to poor plan choices [4] both indicate that cost-based
optimization, half a century after System R, still depends on estimates
that can fail.

### Batch Processing and the MapReduce Episode

Dean and Ghemawat's MapReduce paper reports the system's scale at
Google: in August 2004 it ran 29,423 jobs that read 3,288 terabytes of
input, and the number of separate MapReduce programs in Google's source
tree grew from zero in early 2003 to almost 900 by late September 2004
[6]. On about 1,800 machines a sort of one terabyte took 891 seconds;
disabling backup tasks for stragglers lengthened it by 44 percent, and
killing 200 of 1,746 worker processes mid-run lengthened it by only 5
percent [6]. Rewriting the production web-indexing pipeline on
MapReduce shrank one phase from about 3,800 to about 700 lines of C++
[6].

The later history tempers those results. Stonebraker and Pavlo report
that a 2009 study found data warehouse DBMSs outperforming Hadoop, the
open-source MapReduce clone; that the Hadoop market cratered in the
2010s as developers found it hard to fit applications into the
restricted MapReduce paradigm; that SQL layers such as Hive were built
on top of it; and that Google moved its crawl processing to Bigtable and
announced in 2014 that MapReduce had no place in its technology stack
[4]. The episode illustrates the absorption pattern of the title. In
their account, aspects of MapReduce's scalability, elasticity, and
fault tolerance carried over into distributed relational systems;
MapReduce revived shared-disk architectures with disaggregated storage,
which led to open file formats and data lakes; and its successors,
Spark and Flink, added SQL support [4].

### The Lakehouse Architecture

The lakehouse case rests mainly on its proponents' evidence, which
should be read as such. Armbrust and colleagues, all Databricks
authors, identified four problems with two-tier lake-plus-warehouse
architectures: reliability, data staleness, limited support for
advanced analytics, and total cost of ownership [7]. They cite a
Dimensional Research and Fivetran survey in which 86 percent of
analysts used out-of-date data and 62 percent reported waiting on
engineering resources numerous times per month [7]. In their benchmark
on TPC-DS at scale factor 30,000, Databricks' Delta Engine over Parquet
files gave comparable or better performance than four cloud data
warehouses at a lower price, on clusters of 960 vCPUs; all systems
started with data cached on SSDs, and Delta Engine was 18 percent slower
from a cold cache [7]. Delta Lake grew to about half of Databricks'
compute-hours within three years [7]. The authors also note a
limitation: Delta Lake, Iceberg, and Hudi support transactions on only
one table at a time [7].

Independent assessment is more measured. Stonebraker and Pavlo predict
that cloud object storage using open-source formats will be the OLAP
archetype for the next ten years, but warn that data lakes create new
query-optimization problems because newly ingested files may lack
statistics [4]. Both the convergence claim and the benchmark therefore
remain forecasts and vendor measurements rather than settled findings.

### ETL and ELT

Chaudhuri and Dayal's 1997 survey documents why extract-transform-load
pipelines became a discipline. Data from heterogeneous sources arrives
with inconsistent field lengths, codes, and missing entries, so
warehouses need migration, scrubbing, and auditing tools before loading
[8]. Loads were constrained to small offline windows, sequentially
loading a terabyte could take weeks or months, and full reloads gave way
to incremental refresh using replication that ships either changed rows
or transaction-log records [8]. Armbrust and colleagues describe the
later pattern in which data is first ETLed into a lake and then ELTed
-- loaded first and transformed inside the destination -- into a
warehouse, and argue that each additional ETL or ELT step adds failure
modes and staleness [7].

## Implications

### For Application Developers

Every application that persists state makes a database decision with
long-term consequences, because data is sticky: migrating running
applications is expensive [2][4]. This topic's assessment is that the
evidence above supports transactional relational databases as the
default for systems of record such as orders, payments, and
reservations: they provide atomic, durable, isolated transactions and a
declarative language whose plans can change without changing
application code [2][9][11]. Spanner's designers drew the same conclusion at global
scale, preferring that programmers deal with the performance cost of
transactions rather than code around their absence [17]. This topic's
assessment is that a team should depart from that default only for a
specific workload a relational system handles poorly, not because a
newer data model appears more modern; Stonebraker and Pavlo's warning
never to underestimate the value of good marketing for bad products
applies here [4].

Isolation levels deserve explicit attention. Because the standard's
level names are ambiguous and products implement them differently,
developers should learn what their own system's default level permits:
PostgreSQL's default is Read Committed, MySQL InnoDB's is REPEATABLE
READ, and neither default is serializable [10][11][12]. Invariants that
span several items -- Berenson and colleagues' example is a constraint
that x + y stay positive -- can be broken by write skew under snapshot
isolation [10]. Under
PostgreSQL's Serializable level such anomalies are prevented, but
applications must catch serialization failures and retry the whole
transaction [11].

This topic's assessment is that index design belongs early in schema
design, because the sources' rules are structural: equality-filtered
columns should lead multicolumn indexes, low-selectivity predicates
rarely benefit from B-tree indexes, and every index taxes writes
[8][11]. Where
a team chooses an eventually consistent store, the application inherits
work the database no longer does: tolerating stale reads, resolving
conflicting versions, and, in Dynamo's case, accepting that deleted
items can reappear after reconciliation [5]. Under Cassandra's
last-write-wins model, clock synchronization becomes part of
correctness [16].

### For Data Engineers and Analysts

Data engineering decisions determine where transformation happens and
how fresh analytical data is. The survey evidence cited by Armbrust and
colleagues -- 86 percent of analysts using out-of-date data -- points
to staleness as a central cost of multi-hop pipelines [7]. This topic's
assessment is that each copy and transformation step should be
justified by a requirement, since each adds a failure mode and a delay
[7]. Cleaning remains necessary: Chaudhuri and Dayal list inconsistent
field lengths, descriptions, and value assignments, missing entries, and
integrity-constraint violations as typical defects in source data, and
stress that because a warehouse is used for decision making, its data
must be correct [8]. This topic's assessment is that quality checks belong close to
ingestion, before defects propagate into derived tables. Lakehouse metadata layers can help
by enforcing schemas and constraints on ingested data, as Delta Lake
does [7].

The choice among warehouse, lake, and lakehouse shapes the analytics
platform. Warehouses built on column stores dominate classic OLAP
because of their performance [4]. Lakes on object storage are cheaper
per gigabyte and accessible to non-SQL tools such as Python dataframes,
which matter to data scientists [4]. Lakehouses aim to combine the two
but, as of the proponents' own 2021 description, offered transactions on
only one table at a time [7]. This topic's assessment is that analysts
should treat vendor benchmarks, including the lakehouse TPC-DS results,
as claims to test on their own workloads [7].

### For System Architects

Architects must decide where consistency is required and where latency
or availability matters more, and the sources describe answers that
differ within a single system. Gilbert and Lynch describe systems that segment
their guarantees by data, operation, function, user, or hierarchy -- for
example, strongly consistent checkout and billing records alongside a
highly available shopping cart and slightly stale product information
[14]. Abadi's PACELC framing adds that replication imposes a
consistency-latency trade-off even when the network is healthy,
especially across wide-area links [15]. Brewer's partition-recovery
strategy -- detect, operate in a restricted mode, then compensate --
shows how to bound the damage when consistency is relaxed [13].

Architects should also read the convergence trend carefully. Cloud
object storage and disaggregated compute have pushed DBMS architectures
toward shared-disk designs, which Stonebraker and Pavlo expect to
dominate [4]. Distributed SQL systems such as CockroachDB and TiDB
emerged after NewSQL, and NoSQL vendors added transactions [4]. This
topic's assessment is that the historical separation between
transactional and analytical systems is narrowing but has not
disappeared: OLTP and OLAP workloads still favor different storage
layouts and schemas [4][8], and Stonebraker and Pavlo note that
organizations are more risk-averse about changing OLTP systems than
OLAP systems [4].

### For Data Platform Operations

Running a data platform is an operational discipline as much as an
architectural one. In MVCC systems, updates leave old row versions
behind; PostgreSQL's B-tree indexes accumulate "version churn" index
entries that bottom-up deletion and autovacuum must remove, and tables
with heavy updates and deletes accumulate unused space ("bloat") that can
significantly impact query performance [11][20]. PostgreSQL 19 adds
REPACK (CONCURRENTLY) to reclaim that space without blocking reads or
writes, parallel index vacuuming in autovacuum, and a scoring system to
decide which tables autovacuum processes first [20]. Statistics must
also be kept current for the planner to choose well [11], and plan
regressions after data changes can now be pinned with plan advice in
PostgreSQL [20].

Replication adds its own operational choices. For applications that
send reads to standby replicas, PostgreSQL 19 adds read-your-writes
consistency through a WAIT FOR LSN command, with which a session on a
standby waits until that standby has replayed the write-ahead log up to
a given position before running its query [20]. In this topic's
reading, this is the ELC trade-off of PACELC in operational form: the
application pays latency on the read to obtain consistency with its own
earlier write [15][20].

### For the Computing Stack

Databases and data engineering connect to every other layer of the
computing stack. Cloud computing supplies the elastic infrastructure on
which modern data platforms run; Stonebraker and Pavlo trace the
separation of compute and storage to network bandwidth growing faster
than disk bandwidth, and credit Snowflake with introducing serverless
operation for cloud-native DBMSs [4]. Software architecture patterns
determine how applications use databases, including whether a system
shards data manually, as F1's MySQL deployment did before Spanner, or
relies on a distributed SQL system [4][17]. In this topic's synthesis,
distributed systems theory -- CAP, PACELC, and consensus protocols such
as the Paxos replication Spanner uses -- applies both to databases and
to the decentralized systems that blockchains represent [14][15][17];
Stonebraker and Pavlo judge blockchain databases an inefficient
technology looking for an application [4]. The network protocol
suite supplies the communication links whose failures and delays make
the CAP and PACELC trade-offs unavoidable [14][15].

## Sources

1. Codd, E. F. (1970). "A Relational Model of Data for Large Shared
   Data Banks." Communications of the ACM, 13(6), 377-387.
   https://doi.org/10.1145/362384.362685 [high]

2. Chamberlin, D. (2024). "50 Years of Queries." Communications of the
   ACM, 67(8), 110-121. https://doi.org/10.1145/3649887
   (read at https://cacm.acm.org/research/50-years-of-queries/) [high]

3. IBM. "The relational database." IBM Heritage.
   https://www.ibm.com/history/relational-database [high]

4. Stonebraker, M. & Pavlo, A. (2024). "What Goes Around Comes Around...
   And Around..." ACM SIGMOD Record, 53(2), 21-37.
   https://doi.org/10.1145/3685980.3685984 [high]

5. DeCandia, G., Hastorun, D., Jampani, M., Kakulapati, G., Lakshman,
   A., Pilchin, A., Sivasubramanian, S., Vosshall, P. & Vogels, W.
   (2007). "Dynamo: Amazon's Highly Available Key-value Store."
   Proceedings of the 21st ACM Symposium on Operating Systems Principles
   (SOSP '07), 205-220. https://doi.org/10.1145/1294261.1294281 [high]

6. Dean, J. & Ghemawat, S. (2004). "MapReduce: Simplified Data
   Processing on Large Clusters." Proceedings of the 6th Symposium on
   Operating Systems Design and Implementation (OSDI '04).
   https://static.googleusercontent.com/media/research.google.com/en//archive/mapreduce-osdi04.pdf [high]

7. Armbrust, M., Ghodsi, A., Xin, R. & Zaharia, M. (2021). "Lakehouse:
   A New Generation of Open Platforms that Unify Data Warehousing and
   Advanced Analytics." 11th Conference on Innovative Data Systems
   Research (CIDR 2021). All four authors list a Databricks
   affiliation.
   https://www.vldb.org/cidrdb/papers/2021/cidr2021_paper17.pdf [high]

8. Chaudhuri, S. & Dayal, U. (1997). "An Overview of Data Warehousing
   and OLAP Technology." ACM SIGMOD Record, 26(1), 65-74.
   https://doi.org/10.1145/248603.248616; read as the Microsoft
   Research copy.
   https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/sigrecord.pdf [high]

9. Gray, J. (1981). "The Transaction Concept: Virtues and Limitations."
   Proceedings of the 7th International Conference on Very Large Data
   Bases (VLDB), September 1981; read as Tandem Technical Report
   TR 81.3.
   https://jimgray.azurewebsites.net/papers/thetransactionconcept.pdf [high]

10. Berenson, H., Bernstein, P., Gray, J., Melton, J., O'Neil, E. &
    O'Neil, P. (1995). "A Critique of ANSI SQL Isolation Levels."
    Proceedings of the 1995 ACM SIGMOD International Conference on
    Management of Data, 1-10. https://doi.org/10.1145/223784.223785;
    read as Microsoft Research Technical Report MSR-TR-95-51.
    https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-95-51.pdf [high]

11. PostgreSQL Global Development Group. PostgreSQL 19 Documentation:
    sections 11.1 (Introduction to Indexes), 11.3 (Multicolumn Indexes),
    11.9 (Index-Only Scans and Covering Indexes), 13.1 (Introduction to
    Concurrency Control), 13.2 (Transaction Isolation), and 65.1.4
    (B-Tree Implementation).
    https://www.postgresql.org/docs/19/transaction-iso.html [high]

12. Oracle. MySQL 8.4 Reference Manual, section 17.7.2.1, "Transaction
    Isolation Levels."
    https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html [high]

13. Brewer, E. (2012). "CAP Twelve Years Later: How the 'Rules' Have
    Changed." Computer, 45(2), 23-29.
    https://doi.org/10.1109/MC.2012.37; read as the InfoQ reprint (May
    30, 2012).
    https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed [high]

14. Gilbert, S. & Lynch, N. (2012). "Perspectives on the CAP Theorem."
    Computer, 45(2), 30-36. https://doi.org/10.1109/MC.2011.389; read as
    the authors' version.
    https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf [high]

15. Abadi, D. (2012). "Consistency Tradeoffs in Modern Distributed
    Database System Design: CAP is Only Part of the Story." Computer,
    45(2), 37-42. https://doi.org/10.1109/MC.2012.33; read as the
    author's copy. https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf [high]

16. Apache Software Foundation. Apache Cassandra Documentation
    (latest), Architecture: "Dynamo." Accessed 2026-12-10.
    https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html [high]

17. Corbett, J. C., Dean, J., Epstein, M., Fikes, A., Frost, C., Furman,
    J. J., et al. (2012). "Spanner: Google's Globally-Distributed
    Database." Proceedings of the 10th USENIX Symposium on Operating
    Systems Design and Implementation (OSDI '12), 251-264.
    https://static.googleusercontent.com/media/research.google.com/en//archive/spanner-osdi2012.pdf [high]

18. Boncz, P., Zukowski, M. & Nes, N. (2005). "MonetDB/X100:
    Hyper-Pipelining Query Execution." 2nd Biennial Conference on
    Innovative Data Systems Research (CIDR 2005).
    https://www.cidrdb.org/cidr2005/papers/P19.pdf [high]

19. Stack Overflow (2025). 2025 Developer Survey: section 2,
    "Technology" (Databases), and section 6, "Methodology."
    https://survey.stackoverflow.co/2025/technology [medium]

20. PostgreSQL Global Development Group (2026, November 19).
    "PostgreSQL 19 Released!"
    https://www.postgresql.org/about/news/postgresql-19-released-3449/ [high]

## See Also

- `library/technology/cloud-computing.md` -- the elastic infrastructure
  that modern data platforms run on; compute-storage separation.
- `library/technology/software-architecture-patterns-principles.md` --
  how application architecture determines database interaction patterns.
- `library/technology/blockchain-distributed-ledgers.md` -- distributed
  systems theory applied to decentralized data; CAP theorem in practice.
- `library/technology/internet-tcpip-protocols-routing.md` -- the
  network substrate on which all distributed databases operate.
