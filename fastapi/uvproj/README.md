# observability 

* Telemetry : oTel
* grafana : dashboard 
* Promethus : metrics from system : how much qunatifiable result 
* Loki : log
* Tempo : Trace : Where, how , when + how much


* OTEL : Open telemetry framwork under cloud native computing foundation 
* OTLP : Opem telemetry protocol to transfer data 


# Middleware 
*  **Middleware works in stack fashion in fastapi**
*  First added middleware will run at last 
*  last added middleware will run at first

* app.add_middleware(middleWareA)
* app.add_middleware(middlewareB)

# LGTM : Loki, Grafana, Tempo, Mimer/Promethus

# uv helps to build a packge - i.e. it can directly be shipped and installed by other
# second as a app like fastapi 


# Opentelemetry setup : 
    * add opentelemetry to project
    uv add opentelemetry-api opentelemetry-sdk


    * Open telemetry Instrumentation 


    * Grafana Alloy LGTM's architecure
        * Loki
        * Tempo 
        * Prometheus 



# **Setup**
    Open Telemetry SDK, API -> Local demonset -> OTEL collector ----->Loki
                                                    |       \           /
                                                    |        \         /
                                                    V        Tempo    /
                                                Prometheous   /      /
                                                    \        /      /
                                                     \      /      /
                                                      \    /      /
                                                       \  /      /
                                                        \/      /
                                                        Grafana dashboard

    simple setup : 
        openTelemetry-SDK(inside app) -> OTEL collector(seperate instance) -> Grafana cloud (cloud hosted)


# Grafana ecosystem : 
    * Core : Visual dashbaord 
    * Performance and code profiling
        * Grafana k6 : Load testing 
        * Grafana pyroscope : To test the cpu usage by function and memory leak
    * Grafana incident Mangement : 
        * Grafana on call : To alert on certain metrics 
        * Grafana IRM(Incident resource management)
    * The LGTM backend storage
        * Loki
        * Tempo
        * Mimir/Prometheous

    
* app -> Docker container 
    -> Kubernetes : orchestrate 


* App -> Dockerize 
    * OLTP collector -> Dockerize 
        * grafana cloud for remote storage 
        * Grafana backend storage for local storage 