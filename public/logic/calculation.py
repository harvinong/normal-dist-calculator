from math import ceil, sqrt, exp
from typing import Iterable, Literal, Any
import json

# Load Data
with open("normal_cpf_table_one.json") as file:
    LUT: list[float] = json.load(file)

class normalDist:
    def __init__(self, mean: float = 0, stddev: float = 1) -> None:
        self.mean: float = mean
        self.stddev: float = stddev

    # Z-Score
    def getZScore(self, x: float) -> float:
        return (x - self.mean) / self.stddev
    
    def getXValue(self, z_score: float) -> float:
        return z_score * self.stddev + self.mean
    
    # Empirical Rule
    def testEmpRule(self, rule: Literal[1, 2, 3], dataset: Iterable[int|float]) -> dict[str, float]:
        """
        Test empirical rule, returns a dictionary with keys: "expected", "actual", "error".
        """
        numObs: int = 0
        numTotal: int = 0

        minRange, maxRange = self.getXValue(- rule), self.getXValue(rule)

        for point in dataset:
            numTotal += 1
            if minRange < point < maxRange:
                numObs += 1

        expProb: float = self.probBetween(minRange, maxRange)
        actProb: float = numObs / numTotal

        return {
            "expected": expProb,
            "actual": actProb,
            "error": actProb - expProb
        }

    # Probability Density (Height)
    def probDensity(self, x: float) -> float:
        result = self.getZScore(x)
        result = 0.5 * result * result
        result = exp(result) * self.stddev * 2.5066282746310002 # sqrt(2 * pi) = 2.5066282746310002
        return 1/result

    # Probability Area
    def _probLT_std_pos(self, z_score: float):
        z_1000 = z_score * 1000

        # Edge Cases
        if z_1000 < 0:
            return 0.5
        
        if z_1000 >= 4501:
            return 1.0
        
        # Linear Interpolation
        a = ceil(z_1000)
        f_a = LUT[a] if a < 400 else 1
        f_a_min_1 = LUT[a - 1] if a - 1 >= 0 else 0.5

        return f_a_min_1 + (f_a - f_a_min_1) * (z_1000 - a + 1)

    def probLT(self, x: float):
        z_score = self.getZScore(x)
        if z_score < 0:
            return 1 - self._probLT_std_pos(-z_score)
        else:
            return self._probLT_std_pos(z_score)

    def probGT(self, x: float):
        return 1 - self.probLT(x)

    def probBetween(self, x_min: float, x_max: float):
        return self.probLT(x_max) - self.probLT(x_min)
    

if __name__ == "__main__":
    myNorm = normalDist(41602, 9440)
    # myNorm = normalDist()

    x_min = float(input("x_min = "))
    x_max = float(input("x_max = "))

    print(f"z_min = {myNorm.getZScore(x_min)}")
    print(f"z_max = {myNorm.getZScore(x_max)}")

    print(f"P({x_min} < X < {x_max}) = {myNorm.probBetween(x_min, x_max)}")
    # with open("cigtax.txt") as file:
    #     dataset: list[int] = []
    #     sumX: int = 0
    #     sumXSq: int = 0
    #     total: int = 0
    #     for line in file:
    #         datapoint = int(line.rstrip())
    #         sumX += datapoint
    #         sumXSq += datapoint * datapoint
    #         total += 1
    #         dataset.append(datapoint)
    #     mean: float = sumX / total
    #     variance: float = (sumXSq - sumX * sumX / total) / (total - 1)
    
    # myNorm = normalDist(mean, variance)
    # for i in [1, 2, 3]:
    #     print(myNorm.testEmpRule(i, dataset)) # type: ignore

    