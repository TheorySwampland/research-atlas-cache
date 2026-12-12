# 放大后的原子联合绝对连续与全部线性相位

本端 ising-c4-07，Lacia。采用[原子方向 (1)](normal.md)、[有限散度的秩判据 (1)](rank.md)、[原子标记 (2)–(3)](mark.md)及[双快动量稿 (3)–(4)](packet.md)的候选前提。以下固定伸缩不变概率和多次取样的任意共同子列。未经平均的子列直接适用。记 $\Pi$ 为其样本测度，$\beta_n=\int\eta^{\otimes n}d\Pi$，$n\ge2$，$\eta^a$ 为每份 $\eta$ 的原子部分。

## 结论

对每个 $n\ge1$，
$$
     \boxed{\quad
      \left.\int(\eta^a)^{\otimes n}\,d\Pi
           \right|_{\{x_i\text{ 两两互异}\}}
               \ll {\rm Leb}_n .
         \quad}                                                     \tag{1}
$$
特别可同时标记任意可数份原子，任意固定有限组不同标记的位置联合分布绝对连续。这里允许按样本任意可测地选择标记，也可给样本加任意关于 $\Pi$ 绝对连续的有限权。此式与[原始谱的联合绝对连续](density.md)是两条不同的结论。原始谱上的绝对连续性并未直接传给模糊极限。

对任意固定 $a\in\mathbb R^n$，在 $\beta_n$ 几乎每处，
$$
     \boxed{\quad
       \sum_i a_i x_i=0\quad\Longleftrightarrow\quad
               \sum_{i:\,x_i=x} a_i=0
                    \quad\text{对每个出现的位置 }x.
         \quad}                                                     \tag{2}
$$
即使含非原子成分也成立。$n=1$ 时对单次全测度亦成立，因位置空间已去掉零点。

## 伴随方向

沿用[原子方向稿](normal.md)的 $\mathcal G\subset\mathcal X\oplus\mathcal Y$ 及 $\mathcal N$。凡梯度场 $V\in\mathcal Y$ 支在 $\eta(\{x\})>0$，均可取 $V_l\to V$ 于 $\mathcal Y$，每份有 $u_l\in\mathcal X$ 满足
$$
        \int\!\!\int V_l(\eta,x)\,D(\eta,x)\,\eta(dx)d\Pi
                  =\int u_l(\eta)P(\eta)\,d\Pi
                                \qquad ((P,D)\in\mathcal G).        \tag{3}
$$
事实上 $\mathcal G^\perp$ 的第二坐标投影的闭包正是 $\mathcal N^\perp$，因为其正交补由 $(0,D)\in\mathcal G$ 刻画。用原子方向稿 (1) 即得。这里不要求 $\|u_l\|$ 一致有界。

取 $\varphi\in C_c^\infty(E^n;\mathbb R)$，$E=\mathbb R^\times$。可在 (3) 使用
$$
 \begin{aligned}
       P_\varphi(\eta)&=\int\varphi(\mathbf x)\,d\eta^{\otimes n},\\
       D_\varphi(\eta,z)&=\sum_i\int\partial_i\varphi(\mathbf x)|_{x_i=z}
                                       \prod_{j\ne i}\eta(dx_j).
 \end{aligned}
$$
先对光滑紧张量验证。这些多项式在原点为零，未必在原点邻域为零。取非负光滑紧窗 $h$，在所有各槽支撑邻域为一，乘入 $\chi(\eta(h)/\delta)$，其中 $\chi$ 在 $[0,1]$ 为零、在 $[2,\infty)$ 为一。在 $\eta(h)\le2\delta$ 有 $|P_\varphi|\le C_\varphi\eta(h)^n$，故附加导数 $\delta^{-1}\chi'P_\varphi h'$ 在 $\mathcal Y$ 趋零，用 $\int\eta(|h'|^2)d\Pi<\infty$ 支配即可。原项及梯度由各阶紧集矩控制且在 $\eta(h)=0$ 时为零于相应积分下。再在共同紧盒内用有限张量和作一阶一致逼近得一般式。

## 推到样本坐标

固定离零紧盒 $K^n$，用非负截断 $\chi_0\in C_c^\infty(E^n)$ 在该盒上取一。定义有限测度 $\tau=\chi_0\int\eta^{\otimes n}d\Pi$。对 $n=1$ 同样使用这份测度。取
$$
        V(\eta,z)=a(\eta)g(z)\mathbf1_{\{\eta(\{z\})>0\}}
$$
其中 $a$ 为有界 Borel，$g$ 为光滑紧窗。由上式和 (3)，向量测度
$$
      \chi_0(\mathbf x)
       \int \big(V(\eta,x_1),\ldots,V(\eta,x_n)\big)
                                               \eta^{\otimes n}(d\mathbf x)d\Pi
                                                                    \tag{4}
$$
的 $\tau$ 密度属于[秩稿](rank.md)的 $\mathcal A_\tau$。确实将 $V$ 换成 $V_l$，对测试 $\chi_0\varphi$ 使用 (3)，得到其散度为有限测度。$u_l$ 项由 $u_l\in\mathcal X$ 和紧集上 $2n$ 阶矩支付，截断导数项及 (4) 的一次范数收敛则由 Cauchy 及
$$
        \int\!\!\int_{z\in K'} |V_l-V|(\eta,z)\,\eta(dz)
                                \eta(K')^{n-1}d\Pi
         \le\|V_l-V\|_{\mathcal Y}
                    \left(\int\eta(K')^{2n-1}d\Pi\right)^{1/2}
$$
得到，$K'$ 为覆盖所需支撑的离零紧集。

对 $a$ 取样本空间可数生成代数的指标，对 $g$ 取可数稠密表。若 $\tau$ 有奇异部分，按秩稿，在承载该部分的 Lebesgue 零测集上有可测单位向量 $e(\mathbf x)$ 湮灭这些方向，外面补零。对 (4) 乘 $e$ 和任意有界位置测试，再用 $a$ 的可数表去掉条件平均，得
$$
           \sum_i e_i(\mathbf x)g(x_i)\mathbf1_{\{\eta(\{x_i\})>0\}}
                          =0
$$
在 $\chi_0\,d\Pi\,d\eta^{\otimes n}$ 下对全部 $g$ 同时几乎处处成立。在互异原子组上可将 $g(x_i)$ 任意给定，故该测度的互异原子部分不能落到上述零测集。穷尽 $E^n$ 得 (1)。取定若干原子后，按序抽到这些原子的权为正的各原子质量之积，所以可去掉它而得关于选定标记的断言。

## 无额外共振

固定一个按相同位置作的分割，各组的系数和记为 $b_j$。若有某个 $b_j\ne0$，在固定样本 $\eta$ 的产品测度中，约束 $\sum b_j y_j=0$ 下每个这样的 $y_j$ 都必须落在原子上，除去零测集。确实，重复样本本来就只能读原子；单独出现的样本固定其余位置后，线性关系也只允许一个值。对这组非零系数的互异原子，(1) 排除了该线性关系。略去其余抽样不引入新的正测集合，可先限于紧集再用 Fubini。反向显然，故得 (2)。

因此对 $P\ge R^\gamma$、固定 $\gamma>0$、$f\in C_c^\infty(E^n)$，沿所取共同子列，
$$
 \boxed{\quad
 \lim_R\int f(\mathbf x)e^{iP a\cdot\mathbf x}\,d\beta_{n,R}
    =\int f(\mathbf x)\mathbf1_{\{\text{每个同点组的系数和均为零}\}}
                                                        \,d\beta_n .
        \quad}                                                       \tag{5}
$$
这是[双快动量 (4)](packet.md#更多样本)加 (2)，不再有对 $a$ 的额外一般位置要求。特别，取有限多枚有理独立的非零频率，并以这些频率和相反频率对若干位置窗同时调制，每个混合矩的极限均可用对每枚原子、每个独立频率分别赋予独立均匀单位圆相位来计算，非原子样本在带非零相位的槽中无贡献。只说有至少两份读数的混合矩；控制测度 $\Pi$ 可以不是有限测度。

**限制。** (1) 只检验原子位置，没有证明原子质量的联合密度。对非原子样本，仅 (2) 中每份非零系数涉及一个确定位置的事实足以排除共振，不能据此将包含所有非原子样本的 $\beta_n$ 称为联合绝对连续。
