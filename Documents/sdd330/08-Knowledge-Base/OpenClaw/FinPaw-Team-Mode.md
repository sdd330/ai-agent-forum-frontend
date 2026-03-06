# FinPaw Team Mode Implementation

> Created: 2026-03-05
> Based on: CoPaw / AgentScope multi-agent patterns

## Overview

Implements CoPaw-style Team mode for coordinating financial agents in FinPaw.

## Architecture

```
Team Mode
├── TeamCoordinator    - Orchestrates agent interactions
├── MessageBus        - Inter-agent communication
├── TeamContext       - Shared state management
├── Workflow          - Execution patterns
│   ├── Sequential    - One after another
│   ├── Parallel     - Concurrent execution
│   ├── Hierarchical - Coordinator → Workers
│   └── Conditional  - Route-based execution
└── Predefined Teams
    ├── InvestmentTeam   - Full workflow
    ├── ResearchTeam     - Parallel research
    ├── TradingTeam      - Fast decisions
    └── MultiAdvisorTeam - Debate consensus
```

## Usage

### Basic Usage

```python
from finpaw.team import InvestmentTeam

# Run full investment workflow
result = await InvestmentTeam.run(
    symbol="sh600000",
    kline_data=[...],
    portfolio={}
)
```

### Custom Team

```python
from finpaw.team import TeamCoordinator, TeamConfig
from finpaw.team.coordinator import AgentRole
from finpaw.team.workflow import SequentialWorkflow, Task
from finpaw.agents import AnalystAgent, AdvisorAgent

# Create coordinator
config = TeamConfig(name="MyTeam")
coordinator = TeamCoordinator(config)

# Register agents
coordinator.register_agent(AgentRole.ANALYST, AnalystAgent())
coordinator.register_agent(AgentRole.ADVISOR, AdvisorAgent())

# Define workflow
workflow = SequentialWorkflow(
    name="my_workflow",
    tasks=[
        Task(name="analyze", agent_role="analyst", output_key="analysis"),
        Task(name="advise", agent_role="advisor", output_key="advice")
    ]
)

# Execute
result = await coordinator.execute_workflow(workflow, {"symbol": "sh600000"})
```

### Message Bus Communication

```python
from finpaw.team import MessageBus
from finpaw.team.message_bus import MessagePriority

bus = MessageBus()

# Send direct message
bus.send(
    sender="analyst",
    receiver="advisor",
    message_type="analysis_complete",
    payload={"symbol": "sh600000", "signal": "buy"}
)

# Broadcast
bus.broadcast(
    sender="coordinator",
    message_type="market_update",
    payload={"index": "+2%"}
)

# Subscribe to topics
bus.subscribe("type.analysis_complete", lambda msg: print(msg))
```

### Team Context

```python
from finpaw.team import TeamContext

context = TeamContext()

# Set/get values
context.set("symbol", "sh600000")
context.set("portfolio_value", 100000)

# Scoped contexts
scope = context.create_scope("trade_001")

# Snapshots
snapshot_id = context.snapshot("before_trade")
# ... do work ...
context.restore(snapshot_id)
```

## Predefined Teams

### InvestmentTeam
Full investment workflow: analyze → advise → trade

```python
result = await InvestmentTeam.run(
    symbol="sh600000",
    kline_data=kline_data,
    portfolio=portfolio
)
```

### ResearchTeam
Parallel analysis of multiple stocks

```python
result = await ResearchTeam.run(
    symbols=["sh600000", "sh600036", "sh600519"],
    period="1m"
)
```

### TradingTeam
Fast trading signals

```python
result = await TradingTeam.run(symbol="sh600000")
```

## File Structure

```
src/finpaw/team/
├── __init__.py       # Exports
├── coordinator.py    # TeamCoordinator, MessageBus, TeamContext
├── message_bus.py   # MessageBus (detailed)
├── context.py        # TeamContext (detailed)
├── workflow.py      # Workflow patterns
└── teams.py         # Predefined teams
```

## Agent Roles

| Role | Agent | Capabilities |
|------|-------|--------------|
| ANALYST | AnalystAgent | K-line analysis, indicators, signals |
| ADVISOR | AdvisorAgent | Portfolio advice, risk assessment |
| TRADER | TraderAgent | Trade execution, position management |

## Integration with AgentScope

Based on AgentScope's multi-agent patterns:
- Message hub for flexible orchestration
- Workflow definitions
- State management
- Agent registry

Future: Can integrate with AgentScope Runtime for production deployment.
