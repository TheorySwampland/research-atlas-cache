# 其余物理输入的核对

以 [`30f74d7` 的输入表](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/output/ade-identification.md#retained-physical-input) 为索引。核对来源与强度，沿用已有条件推导。

## 局域操作和张量支

* [BRvR v2 §2、附录 A、D](https://arxiv.org/html/1404.1079v2#S2) 的径向伴随、正算符和谐和代表就是题面所选嵌入。平直空间 Ward 恒等式、下降、分离点局域乘积、固定纯真空的聚类及物理零范数商属于这里使用的通常幺正 SCFT 框架。下降的具体应用沿用旧稿 [holomorphic-source-construction](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/holomorphic-source-construction.md)。没有将外部的形式 CE 或 BV 上同调等同于物理空间。
* [BRvR §4 开头](https://arxiv.org/html/1404.1079v2#S4) 在 $\mathbb C^l/W$ 上按不变多项式指派原始算符。按题给的**标准 Casimir 指派**，使用这些指定算符的真空函数 $f_i$。这里不预设全部半 BPS 算符都被真空函数分离。若只给出某些维数而删去该指派，不能推出这些函数。正规点的线性零动量耦合是对邻近常真空值求导，所需输入只到单次插入。
* [Córdova–Dumitrescu–Yin §2、§3.1–§3.2 (3.10)–(3.16)](https://arxiv.org/html/1505.03850#S3.SS2) 说明两导数度量的刚性、正规点的秩多个自由张量、Cartan 正定配对与高导数无关耦合。相同文献明确将小圆原点低能有效理论取为对应 ADE 极大杨–米尔斯。该陈述只适用于能量远小于 KK 尺度。在变半径几何下的一致控制另行讨论。
* 以上与[物理 PBW 下界](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/physical-pbw-theorem.md)的要求相符。五球下降响应及与 OPE 的比较是本机既有推导，不能标作这些论文已证明的结果。

## D 型外自同构

[Wang–Xie §1 表 1、2](https://arxiv.org/html/1805.08839#S1) 明确给出保超 Kähler 结构的 ADE 奇点对称，含 $D_n$ 的 $\mathbb Z_2$、$D_4$ 的 $S_3$，以及 $E_6$ 的 $\mathbb Z_2$。另见 [Distler–Ergun–Shehper](https://arxiv.org/abs/2112.10227) 对 $D_4$ 的非交换扭转。这里只用它们作为通常的体理论对称。其在塌缩二周上的作用是 Dynkin 图作用，保持超荷、应力张量和局域 OPE。相对理论的绝对化可能交换非局域算符的极化；真空小球没有这项选择。

对 $D_n$，换一个 Cartan 坐标的符号实现外反射。它固定偶幂和并反转 $\prod x_i$。因此在偶数 $n$ 的同次空间内也可按特征号分离 Pfaffian。$D_4$ 的三个八维表示的四次迹由试旋互换。模二次不变量的平方，它们的和为零且张成二维空间。具体地，向量迹为 $2p_4$，两种半旋量迹为 $3p_2^2/2-p_4\pm12\prod x_i$，$p_m=\sum x_i^m$。六次原始方向是一维，被换号反射固定，因而是 $S_3$ 单态。有限群平均给出等变齐次提升。一旦谱上界成立，旧稿的 PBW 结论也给半 BPS 最高层的忠实真空函数，故不需假设任意 UV 算符的张量支限制都单射。这些事实覆盖 [D 型通用论证](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/de-identification.md) 和独立 $D_4$ 路线用到的对称输入。

## 中心荷的证据层次

[BRvR §3–§4](https://arxiv.org/html/1404.1079v2#S3) 用应力张量 Ward 归一化和单自由张量定标联系六维两点系数与平面中心荷。ADE 数值 $l+4h^\vee d$ 是标准物理结果，见 [Córdova–Dumitrescu–Intriligator (5.1)](https://arxiv.org/html/1912.13475#S5.SS1)、[Córdova–Jafferis (6.5)](https://arxiv.org/html/1605.03997#S6.SS2)。但文献间引用须注意三点。

* [1505.03850 (1.6) 及表 1](https://arxiv.org/html/1505.03850#S1) 对这里的 $c$ 明确用 conjecture。不能用该文已求出的 $a$ 与 R 异常直接代替。
* [1912.13475 §4.2–§4.3](https://arxiv.org/html/1912.13475#S4.SS2) 在一般 $(1,0)$ 线性关系中使用了假设及 $(2,0)$ 例子作定标，不能以反向代入同一个例子当作独立证明。
* [Bobev–Bomans–Gautason (4.9)–(4.16)](https://arxiv.org/html/2010.02267v2#S4.SS2) 直接对 ADE 的 $I_8$ 使用等变积分给出所需的平面中心荷，不用球面三片指标或 W 生成元假设。其物理依据是扭转后固定平面的异常传递。用法上可直接把两个正规根代为 $t_C,\lambda_1+\lambda_2$，取 $t_C^2$ 系数并除以 $\lambda_1\lambda_2$，得 $(l+hd(\lambda_1+\lambda_2)^2/(\lambda_1\lambda_2))/24$，同角速给所需值。这避开该文中间式 (4.12) 的 $p_2(N)$ 行少写的一个 Euler 类（$(\lambda_1+\lambda_2)^2=p_1+2e$）。该工作本身没有证明物理强生成。

旧稿使用该标准中心荷。若把要求提高到仅从局域 Ward 与 $I_8$ 导出，则须说明等变异常传递为何适用于同一个物理应力算符，或独立验证六维的 $c$ 关系。[本次的新推导](central.md)采用平行超荷背景独立检验六维关系。此问题与指标的普通维数问题不同。
