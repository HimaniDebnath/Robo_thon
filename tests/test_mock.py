import sys
import unittest
from unittest.mock import MagicMock, patch

# Add src to path
sys.path.append(".")

from src.robot import Robot
from src.llm_client import LLMClient

class TestSafeExecution(unittest.TestCase):
    @patch('src.robot.LLMClient')
    @patch('src.robot.Confirm')
    def test_robot_execution(self, MockConfirm, MockLLMClient):
        # Mock LLM Client
        mock_llm_instance = MockLLMClient.return_value
        mock_llm_instance.generate_code.return_value = "print('Hello World')"
        
        # Mock Confirmation to be True
        MockConfirm.ask.return_value = True
        
        # Initialize Robot
        robot = Robot()
        
        # Capture stdout
        with patch('sys.stdout') as mock_stdout:
            robot.execute_task("Say hello")
            
        # Verify generate_code was called
        mock_llm_instance.generate_code.assert_called_with("Say hello")
        
        # Verify confirmation was asked
        MockConfirm.ask.assert_called()

if __name__ == '__main__':
    unittest.main()
