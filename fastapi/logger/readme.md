# logging & Observability in production system 



### Observability : 
    Logs
    Metrics
    Traces 
        Mailing, Slack


### Log level : 
    DEBUG
    INFO
    ERROR
    WARNING
    CRITICAL


### General steps involved : 
    * Get it 
    * Configure it 
    * Use 

### Logger steps : 
    * Create logger / Get logger 
    * Configure it 
    * Use it 

### Monitoring : 
    * Latency 
    * Request( Traffic per second ) 
    * Errors ( How many requests are failing )
    * Saturation (System resource Utilization )

# Tools : 
    * Opentelemetry : Configuration
    * Promethus : Metrics
    * Loki : Log
    * tempo : Tracing
    * Grafana : Dashboard 
    * ALert : Mail, Slack team 


# Technical metrics : 
    P95 latency = 220ms
    Error rate = 0.4%
    CPU = 65%

# Business metrics : 
    Bookings = 183
    New users = 72
    Membership purchases = 24
    Payment failures = 3

# SLI, SLO, SLA 
* Service level Agreement : 
* Service level Objective : 99.9 % uptime 
* Service level Indicator

I'm doing terrific


# Request flow : 
    user -> Request (Router) -> Middleware ->  Service -> Log -> Response 
                                                 |
                                                 v
                                                Error -> Log -> Response Obvservability 



# What should you monitor : 

    Application 
        Request count
        Request latency
        Error rate
        HTTP status codes
        Active requests

    Python Process
        CPU
        Memory
        Process restarts
        Worker count

    Database connectivity
        Connections
        Connection pool usage
        Query latency
        Slow queries
        Locks
        Deadlocks
        Transactions
        Database size

    Infrastrucuture : 
        CPU
        RAM
        Disk
        Network
        Container restarts
        Node health

    Business Matrics 
        registrations/day
        bookings/day
        membership purchases
        cancellations
        payment failures
        class attendance


[link](https://en.wikipedia.org/wiki/Twelve-Factor_App_methodology)


# Logging flow : 
    * Logger 
    * Log Record 
    * Handler 
    * Formatter 
    * Output 