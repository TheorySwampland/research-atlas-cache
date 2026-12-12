# Antipodal Duality #26

* 目标为 [Atlas #26](../../problem.md) 全命题，涵盖欧氏有限限制、两端权重 $2L$ 的 MPL 表示和每阶最大符号反序相等。
* 路线是从独立物理定义寻找同时控制函数类别与反序的递推。先核对已有工作，分清解析存在性和物理系数比较。
* 状态为在研，2026-12-11 PST 启动，端名 `atlas-26`，Lacia。
* 结论为原题仍未解决。已证明给定有理字母常系数函数类时的全权有限重建定理。尚未从物理定义得到所需函数类与反序比较。

## 问题

固定 [Dixon、Gürdoğan、McLeod、Wilhelm v2](https://arxiv.org/abs/2112.06243v2) 式 (1) 至 (5) 的耦合与 BDS-like 减除，去掉 cosmic 除因子。取平面四维 $\mathcal N=4$ SYM 六点 MHV 振幅 $\widetilde A_6$ 和手征应力张量多重态三点 MHV 形状因子 $\widetilde F_3$ 各自的 $g^{2L}$ 系数。在 $u,v,w>0$ 且 $u+v+w=1$ 上，令

$$
\phi=\left(\frac{vw}{(1-v)(1-w)},\frac{wu}{(1-w)(1-u)},\frac{uv}{(1-u)(1-v)}\right).
$$

须对每个 $L\ge1$ 先证明 $\phi^*\widetilde A_6^{(L)}$ 在欧氏支有限，再建立两函数的指定 MPL 表示与最大符号，并在乘法字母关系下证明

$$
\mathcal S_{2L}(\widetilde F_3^{(L)})
=\operatorname{rev}\mathcal S_{2L}(\phi^*\widetilde A_6^{(L)}).
$$

两端必须独立确定。无须在整个六点运动学空间获得 MPL 定理，也无须确定超出符号的函数等式。

## 索引

* [版本、历史与查重](source.md)
* [两端点传输](transport.md) 给出从普通点 Taylor 系数直接提取最高长度的同余定理和反序检验。
* [有限阶重建](jet.md) 给出无须取素数极限、只用同一条斜线的普通点与共线点两种精确公式。所需展开阶随环数增长。
