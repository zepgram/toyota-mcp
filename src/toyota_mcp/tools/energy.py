from mcp.server import MCPServer
from mcp.server.mcpserver import Context

from toyota_mcp.gateway import AppContext
from toyota_mcp.models import EnergyReport
from toyota_mcp.tools.base import READ_ONLY


def register(mcp: MCPServer) -> None:
    @mcp.tool(title="Fuel, range, battery and odometer", annotations=READ_ONLY)
    async def toyota_get_energy(ctx: Context[AppContext]) -> EnergyReport:
        """Remaining fuel, driving range, odometer and (when applicable) battery state.

        Use for: how much range is left? how full is the tank? is it charging?
        how many kilometers/miles are on the car?
        On self-charging full hybrids Toyota exposes no battery data — the
        response says so explicitly in battery_note instead of returning nulls.
        """
        gateway = ctx.request_context.lifespan_context.gateway
        dashboard, freshness = await gateway.dashboard()
        powertrain = await gateway.powertrain()
        return EnergyReport.from_dashboard(dashboard, powertrain, freshness)
