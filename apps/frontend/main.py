from flask import Flask
from opentelementry import trace
from opentelementry.sdk.trace import TraceProvider
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter



app = Flask(__name__)

# setup OTEL tracing 

trace.set_tracer_provider(TraceProvider())
tracer = trace.get_tracer(__name__)
otlp_exporter = OTLPSpanExporter(endpoint="otel-collector:4317", insecure=True)
span_processor = BatchSpanProcessor(otlp_exporter)
trace.get_tracer_provider().add_span_processor(span_processor)

FlaskInstrumentor().instrument_app(app)

@app.route("/")
def hello():
    with tracer.start_as_current_span("hello-span"):
        return "Hello from Frontend!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
