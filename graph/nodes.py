from agents.kotlin_agent import KotlinAgent
from agents.swift_agent import SwiftAgent
from agents.react_native_agent import ReactNativeAgent
from agents.flutter_agent import FlutterAgent
from agents.codegen_agent import CodeGenAgent
from agents.validator_agent import ValidatorAgent

kotlin = KotlinAgent()
swift = SwiftAgent()
rn = ReactNativeAgent()
flutter = FlutterAgent()
codegen = CodeGenAgent()
validator = ValidatorAgent()


def run_kotlin(s):
    return {"input": s["input"], "output": kotlin.fix_code(s["input"]), "validation": None}


def run_swift(s):
    return {"input": s["input"], "output": swift.fix_code(s["input"]), "validation": None}


def run_react_native(s):
    return {"input": s["input"], "output": rn.fix_code(s["input"]), "validation": None}


def run_flutter(s):
    return {"input": s["input"], "output": flutter.fix_code(s["input"]), "validation": None}


def run_codegen(s):
    return {"input": s["input"], "output": codegen.generate(s["input"]), "validation": "PASS"}


def validate_output(s):
    result = validator.run(s["output"])
    return {**s, "validation": result.strip()}
