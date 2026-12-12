# 一枚非标量局域算子的刚体轨道

本端 ising-03，Lacia。2026-12-12 UTC。任何一条题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的实际磁切线，增广网。沿用[全偶 (1)](even.md)、[偶楔选择 (1)](lift.md)、ising-trace [局域投影 (2)](../../20261212-ising-trace-ward/projection.md)、08 [局域刚体荷 (5)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)、t16x [楔与真面 (1)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)及各自候选上游。以下使用的投影结论是满足该稿局域提升条件的有界真空算子将 $T(f)\Omega$ 变成一个共同实倍数的 $T(f)\Omega$。

## 命题

给定任意一枚非标量有界局域元 $A$，其定位菱形 $O$ 有界。取全部 Poincaré 变换、反射、翻号、伴随下的像。对开楔 $W$，以其中所标菱形闭包在 $W$ 内的像生成 $\mathcal N(W)$。则
$$
   \boxed{\qquad
       \mathcal N(W)=
          \begin{cases}
             \mathcal W(W)^{\rm even}, & A\text{ 翻号偶},\\
             \mathcal W(W),& A\text{ 有非零的翻号奇部}.
          \end{cases}
     \qquad}                                                        \tag{1}
$$
定位菱形可固定，故生成表不需要任何缩小的副本。若只关心偶情形，翻号这一步可以删去。结论仅关于楔，不允许用固定大小的元生成容不下它的小盘。

## 楔上的提升

将全部像作用于真空并允许有限乘积及线性组合，空积也计入。取闭张成为 $\mathcal K$，正交投影为 $P$。$P$ 与上述几何对称、翻号及全部生成元对易。任一开楔都有 $\overline{\mathcal N(W)\Omega}=\mathcal K$。事实上固定一串刚体像，各自可在平移参数的一个开片内严格放入 $W$。乘积真空向量在相邻平移差和最后一枚的平移变量上有正能量管。与它在这些开片配对为零的向量对任意独立平移的配对均为零，由逐变量管边唯一性。此论证不须各个像彼此类空。

由楔模协变，$\mathcal N(W)$ 在楔模群下不变。按[独立平移稿 (1)](motion.md)前的楔压缩或 ising-trace 的局域投影稿，$\mathcal N(W)$ 在 $\mathcal K$ 的限制忠实，Tomita 模共轭为楔模共轭的限制。于是对所有全楔元 $F$ 有唯一的 $E_W(F)\in\mathcal N(W)$ 满足
$$
      E_W(F)\Omega=PF\Omega,\qquad
       \|E_W(F)\|\le\|F\|.
$$
对严格包含同一闭小菱形的各楔，提升在真空上相同，相邻楔的共同对面小片给出算子相同，连通路径给全体一致。故 $P$ 满足所引局域投影 (2)。有 $a\in\mathbb R$ 使
$$
                          P T(f)\Omega=a T(f)\Omega
                                      \quad\text{对所有张量窗}.       \tag{2}
$$

## 非平凡轨道必见应力

若 $PT(f)\Omega$ 全部为零，取一对互补楔内各自有紧定位的生成元的有界自伴多项式 $F,G$。令 $F$ 先作很小的光滑群卷积保留余量与有界定位。它与 $G$ 均保持 $\mathcal K$。由 08 刚体荷 (5) 对楔推进生成元 $K_W$ 有
$$
           \langle G\Omega,K_W F\Omega\rangle
                =\langle J_F\Omega,FG\Omega\rangle
                   -\langle FG\Omega,J_F\Omega\rangle=0 ,
$$
其中 $J_F$ 为一枚紧支应力测试。对面多项式的真空列在 $\mathcal K$ 复全，故 $K_W F\Omega=0$。卷积可取在每个因子仍严格位于楔中的邻域。去卷积时只用零空间的闭性，所以 $K_W$ 在 $\mathcal K$ 上平凡。

对所有楔施行，平移后两推进之差对应的平移群在 $\mathcal K$ 上也平凡。可直接在有限维 Poincaré 群组合，不需相减无界生成元。由真空唯一性，$\mathcal K=\mathbb C\Omega$，这与 $A$ 局域非标量和真空分离矛盾。于是 (2) 中 $a=1$。

任一紧支 $T(f)$ 的真空向量已在 $\mathcal K$。取一枚与其支撑严格类空的开楔，用其中 $\mathcal N$ 的平滑有界元 $B$，则
$$
                T(f)B\Omega=B T(f)\Omega\in\mathcal K .
$$
这里可取紧定位乘积并作共同小时间卷积，故这批 $B\Omega$ 对 $\mathcal K$ 内各固定能量图稠密。由应力能量图界，$T(f)$ 将 $\mathcal K$ 中的光滑向量送入 $\mathcal K$。于是由[全偶](even.md)得 $\mathcal H^+\subset\mathcal K$。对任意楔的偶元 $C$，$E_W(C)\Omega=PC\Omega=C\Omega$，故 $C\in\mathcal N(W)$。偶情形得证。

## 若含奇部

各有界局部偶元都在某个这样的楔中，故 $P$ 与之对易。全局代数为 $B(\mathcal H)$。一个直接证明是所有真面乘法都在全局代数内，故其交换子为某些面乘法。与任意盘的有缓冲更新对易，给定盘外后乘子与盘内一枚严格正秩一投影对易，故乘子只读盘外。取越来越大的盘，远距混合使这个有界乘子与任意固定小片记录独立，从而为常数。

因此全体局部偶元生成 $B(\mathcal H^+)\oplus B(\mathcal H^-)$，只需在全局有界强逼近后作翻号平均。若 $A$ 有奇部，$\mathcal K$ 包含一枚非零奇向量，因真空对该定位分离。由对易性 $\mathcal K$ 包含全部奇空间。于是 $P=1$，楔提升给 $\mathcal N(W)=\mathcal W(W)$。

## 跨切线

同一已知定位、同奇偶类型的两枚探针，只要所有带标签的刚体像及伴随的真空乘积相同，Gram 构造就给两个循环空间之间的保真空酉。在多项式真空列上它交织每个有界生成元，故交织两枚指定楔的相应代数。由 (1) 及[偶楔选择](lift.md)或 t16x 的全楔选择，两场律相同到正倍数。对普通手性无要求，但使用反射后标签时要在两侧一致。未证明一般切线存在具有相同轨道真空矩的非标量探针。
