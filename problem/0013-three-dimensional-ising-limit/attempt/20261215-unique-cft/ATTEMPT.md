# 唯一共形标度极限的形式化补证

* **目标**　从零外场临界最近邻 Ising 自由态到唯一非高斯共形场，覆盖全部正实格距和任意正单位下的非零弱极限。纯幂归一化的振幅另列。
* **路线**　依照[全格距候选证明](../20261214-absolute-magnetization/work/result.md)，在实际极限上核验直扫、取等、端值和局部消漂移。并行推进 Ising II 有限观测证明。
* **状态**　进行中。纸面论证按各页声明的输入理解。已形式化的范围见[下游工程](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/ENTRY.md)与[接力说明](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/work/HANDOFF.md)。
* **一句话结论**　已能从格点选出磁化场、直扫量和条带量同时收敛且直扫极限不大于条带极限的一列，反向比较与唯一性仍在核验。

## 核对入口

* [严格滑动幂](work/direct-power.md) 用反射正性、四点亏损和调和函数消去 Coulomb 分支。结合平方泡上界给严格两侧幂。实际 Lean 入口为 [BubbleFinal](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Lattice/BubbleFinal.lean)。
* [有限观测](work/conformal.md) 从一枚实际伸缩固定场推 Ward 恒等式。配合[有限图接触](work/conformal-contact.md)、[局部擦场](work/conformal-screen.md)、[观测密度](work/conformal-observation.md)与[碰撞](work/conformal-collision.md)逐项复核。未预设全格距收敛。
* [局部性](work/locality.md) 通过矩阵变分比较两侧相对熵。[窄带删除](work/locality-record.md)与[条件核](work/locality-kernel.md)给实际格点入口。[平面附近体场](work/locality-germ.md)和[楔](work/locality-wedge.md)处理连续侧候选输入。
* [圆角和端值](work/fillet.md) 给出 [collar (1)](../20261214-absolute-magnetization/work/collar.md) 的割线修正。该处原右导数不等式对一般凹函数不成立，反例、两种短臂上盖、二幂费用和整段删窗已分别在 [ConcaveArm](https://github.com/TheorySwampland/three-dimensional-ising--lean/tree/main/research/unique-cft-lean/output/UniqueCFT/Analysis/ConcaveArm) 与 [Collar](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Geometry/Collar.lean) 中核验。几何测量前件仍单列。
* [脉冲](work/fillet-word.md)、[费用](work/fillet-cost.md)、[剖面](work/fillet-profile.md)和[相对模比](work/fillet-relative.md)接取等链。[截锥平均](work/fillet-cone.md)和[Abel 反演](work/fillet-abel.md)用有限差分和绝对可积换序。
* [局部无漂移](work/rigidity.md) 汇总分块条件表、标记读数和取等场端点。参看[整面薄层](work/rigidity-collar.md)、[有限字母](work/rigidity-letter.md)和[合流](work/rigidity-close.md)。
* [直接比较](work/direct.md) 与 [镜面路径](work/direct-walk.md) 是备选推导。[第一例](work/direct-barrier.md)和[第二例](work/direct-response.md)用于核对抽象条件的适用范围。两例均不反驳题定 Ising 模型的结论。
