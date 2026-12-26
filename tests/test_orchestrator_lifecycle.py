from pathlib import Path
import asyncio
import importlib.util
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "upstream/WSL/benchmark/Agents/Orchestrator.py"
spec = importlib.util.spec_from_file_location("wsl_orchestrator", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
class EchoAgent(module.BaseAgent):
    def __init__(self):
        super().__init__(module.AgentType.COORDINATOR, "Echo", ["echo"])
    async def execute(self, task):
        return {"echo": task.payload["value"]}
class OrchestratorLifecycleTests(unittest.TestCase):
    def test_task_create_and_successful_lifecycle(self):
        task = module.Task.create("echo", module.AgentType.COORDINATOR, {"value": "ok"}, timeout_sec=2)
        done = asyncio.run(EchoAgent().run_task(task))
        self.assertEqual(done.status, module.TaskStatus.COMPLETED)
        self.assertEqual(done.result, {"echo": "ok"})
        self.assertTrue(done.started_at and done.completed_at)
    def test_unknown_task_failure_is_recorded(self):
        class FailingAgent(EchoAgent):
            async def execute(self, task): raise ValueError("expected")
        task = module.Task.create("bad", module.AgentType.COORDINATOR, {})
        done = asyncio.run(FailingAgent().run_task(task))
        self.assertEqual(done.status, module.TaskStatus.FAILED)
        self.assertIn("expected", done.error_message)
if __name__ == "__main__": unittest.main()
