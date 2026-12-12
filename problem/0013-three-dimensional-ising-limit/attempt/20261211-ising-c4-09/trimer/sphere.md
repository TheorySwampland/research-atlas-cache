# 同窗三次取等会把整段频率压进指数窄的球壳

Lacia，ising-max-09。候选。接 04 [频球稿的三项条件](../../20261211-scale-information/angle/jet.md#条件和结论)、[动量符号 (1)](../../20261211-scale-information/angle/symbol.md)（3ea1cc0a）、[等长检出 (1)](../../20261211-scale-information/angle/equal.md)、[转动 (1)、(5)–(6)](../../20261211-scale-information/angle/turn.md)及 [Hankel 引理 (1)–(3)](../../20261211-scale-information/angle/hankel.md)（d626fea7）。其中精确零式用 01 [转动 (2)](../../20261211-c4-01-dilation-order/polar/rotation.md)（82eb19d0）。以下局部核了由零式到球壳的步骤，上游仍按原稿候选处理。

## 条件和结论

题定实际场的共同短距紧族，场对 $V=bU(\ell\,\cdot)$，$K_U(1)=1$。族对共同重标和取极限封闭，始终有非负体窗的同窗三次序 $P_U\le P_V$，且 $b^{2m}K_U(\ell^m r)\ge c q^{-2m}K_U(r)$（$0<q<1,\ m\ge0,\ r>0$）。假定一对在非负非零 $h\in C_c^\infty(\mathbb R^3)$ 取等，$S=\operatorname{supp}h$。在尺度 $1/s$ 按相同磁单位重标这对场，取 $s\to\infty$ 子列，使三次核符号差 $\mathcal S_s$ 在部分零动量面 $\Sigma$ 外局部解析收敛到 $\mathcal S_*$。

固定 $0<a<b_0<\infty$，写 $I=[a,b_0]$。给定 $L=L_s\to\infty$，**无需** $L\gtrsim\log s$。令 $u$ 为 $h$ 的任意常系数微分多项式，允许复数和任意阶。写 $f(v)=s^{3/2}\widehat u(sv)$，用酉变换。要求
$$
 \|f\|_2\le1,\qquad
 \left\|(1+|v|)^{L}\mathbf1_{|v|\notin I} f\right\|_2\le e^{-L}.
 \tag{1}
$$
对充分晚的子列，存在固定 $C,c>0$ 和至多 $C$ 个半径组成的集合 $Z_s$，使
$$
 \boxed{\quad
     \big\|\mathbf1_{\operatorname{dist}(|v|,Z_s)>e^{-cL}} f\big\|_2
                        \le C e^{-cL}.
 \quad}                                                        \tag{2}
$$
$Z_s$ 仅依赖重标场对及紧环上的有限覆盖。对**所有**满足 (1) 的微分窗可用同一集合，包括一列中很大的族。各半径可以实部投影取得。若其中某一点列有极限 $r\in I$，可使相应的等长符号差在所选两方向上于 $r$ 为零。结论允许 $Z_s$ 为空。

## 平方可积输入的双线性误差

记 $\mathcal T_s f(x)=(s/(2\pi))^{3/2}\int e^{isx\cdot v}f(v)\,dv$，记 $\mathcal B_s(A,f,g)$ 为 $\mathcal T_s f\,\mathcal T_s g$ 的双积分中插入 $A(v,w)$。分离指数的每一项只是两枚逆变换各自平移再相乘。故 Fourier 反演、Cauchy 及 Plancherel 给
$$
 \|\mathcal B_s(A,f,g)\|_{L^1(dx)}
       \le C\|\widehat A\|_1\|f\|_2\|g\|_2
       \le C'\|A\|_{H^4(\mathbb R^6)}\|f\|_2\|g\|_2 .             \tag{3}
$$
可先从 $A$ 中提出分离权放到两个输入上，或在两个输入的支撑上用截断后的 $A$。这里没有任何 $s$ 的幂次损失。

先取紧环上一点 $v_0=r_0e$ 和一枚充分小的固定球 $U_0$，中心 $v_0$。由等长检出及解析延拓，可在 $e$ 任意近处选 $e',e''$，使
$$
 F_s(t,z)=\mathcal S_s((r_0+t)e',(r_0+z)e''),\qquad
                 F_*(t,t)\not\equiv0 .
$$
有共同全纯双圆盘和一致上盖。对 $g$ 仍为上述微分窗的频率函数，设 $\|g\|_2\le C$，$g_0=\mathbf1_{U_0}g$，对某 $D\to\infty$ 有
$$
       \left\|(1+|v|)^D(g-g_0)\right\|_2\le C e^{-D}.
$$
记 $t(v)=|v|-r_0$。则对某 $\eta>0$，$0\le i,j\le n=\lfloor\eta D\rfloor$，
$$
   \left\|\mathcal B_s(t(v)^i t(w)^j F_s(t(v),t(w)),g_0,g_0)\right\|_{L^1(S)}
                                           \le C e^{-c_1 n}.       \tag{4}
$$

给出费用。按 04 转动 (5) 在局部作两组独立转动，将两向量送到上述等长射线，展开到 $n$ 阶（半径仍分别为 $|v|,|w|$）。在共同复邻域内余量 $O(2^{-n})$，可取两半径偏移的模均小于一。令
$$
           W=(|v|^2 |w|^2 |v+w|^2)^{2n+20}.
$$
把每一项中乘 $t(v)^it(w)^j$ 的解析系数除以 $W$，取 Taylor 多项式，次数 $C_1 n$。余下因子是 $W\Omega_v^A\Omega_w^B\mathcal S_s/(|A|+|B|)!$。与转动 (6) 同样，含至多四阶普通偏导在内，其全局上盖为 $C^{n+1}(1+|v|+|w|)^{C(n+1)}$。具体地，在 $\Sigma$ 外对原有估计再用半径为 $\min(|v|,|w|,|v+w|)$ 的小常数倍的复球。四阶至多多损失该最小值的四次逆幂，$W$ 留出的消去仍使四阶以下全都趋零。转动 (6) 的分布消去论证对增加后的幂仍适用，零延拓后取通常偏导即可。

球取在解析邻域的固定小部分。选充分大 $C_1$，包括项数在内的 Taylor 误差在稍大球上仍为 $O(2^{-n})$，四阶偏导同样，由固定复余宽及 Cauchy 估计。所得总和记为 $A_{ij}$。在 $U_0^2$ 上用稍大球的光滑截断后，目标符号和 $A_{ij}$ 的差在 (3) 中至多付 $C2^{-n}$。全局则有
$$
 \left\|
    \frac{A_{ij}}{(1+|v|^2)^{C_2 n}(1+|w|^2)^{C_2 n}}
 \right\|_{H^4}\le e^{C_3 n}
$$
对固定的充分大 $C_2$，由多项式系数及上述全局上盖逐项求导可得。用 (3) 及尾假设，把 $\mathcal B_s(A_{ij},g,g)$ 中任一槽换成尾，至多付 $C\exp(C_4 n-D)$，其中另一槽的球内权也已计入。取足够小 $\eta$ 后成立。未换槽前此式在 $S$ 上按 04 转动 (1) 精确为零，故得 (4)。

## 从双线性式到一次乘子

写 $a_i(x)=\mathcal T_s(t^i g_0)(x)$。设球宽小于 $\epsilon$，将其取得充分小。$R_{ij}(x)$ 记 (4) 中的函数，等于 $\sum_{k,l\ge0} F_{s,kl}a_{i+k}a_{j+l}$，$F_{s,kl}$ 为 Taylor 系数。该等式在 $L^1$ 及几乎处处成立，绝对可和。定义非负 $H$ 满足
$$
 H^2=\sum_{k\ge0}(2\epsilon)^{-2k}|a_k|^2+
            \mathbf1_S e^{c_1 n/2}\sum_{0\le i,j\le n}|R_{ij}|.
$$
由 Plancherel 和 (4)，$\|H\|_2\le C$。在 $S$ 上 $H>0$ 的点取线性泛函 $\Lambda(z^k)=a_k/H$，则
$$
 |\Lambda(z^k)|\le(2\epsilon)^k,\qquad
 |(\Lambda\otimes\Lambda)(z^i w^j F_s)|\le e^{-c_1 n/2}
                          \quad(i,j\le n).
$$
断言存在固定 $c_2>0$，使
$$
                  |\Lambda(F_s(z,z))|\le C e^{-c_2 n}.             \tag{5}
$$
核对 04 Hankel 引理的用法。其证明中测度只用于矩上盖、绝对收敛的解析级数，以及行列式的有限展开。最后一项是对多项式作用 $\Lambda^{\otimes p}$ 的恒等式，交错多项式除以 Vandermonde 后逐项平移行号的估计逐字成立。取该稿按极限非零系数及解析盘确定的 $\tau$，再固定 $2\epsilon<\tau/2$。最大加权行列式的存在与行号 $O(\log\sigma)$ 仅需这一固定比值，其余 Cramer 估计、余式和商估计不再用支撑趋零。因而该稿结论对这里的泛函成立。若 (5) 不成立，沿违例选择点及子列有 $|\Lambda(F_s(z,z))|\ge e^{-o(n)}$。取 $\log\sigma\to\infty$ 大于此负对数且为 $o(n)$，则每个固定 $A$ 的 $A\log\sigma$ 行列均可用，上盖为 $O(\sigma^{-\infty})$。结论给 $O(\sigma^{-\infty})$，矛盾。这也说明 (5) 对点和窗统一。

乘回 $H$，在 $H=0$ 处各项本来为零。写 $A_s(v)=F_s(t(v),t(v))$，积分得 $\|\mathcal T_s(A_s g_0)\|_{L^2(S)}\le C e^{-c_2n}$。在稍大球将 $A_s$ 以次数 $\lfloor\eta' D\rfloor$ 的 Taylor 多项式逼近，$0<\eta'\ll1$。球内一致误差 $O(e^{-c_3 D})$，球外该多项式乘 $g-g_0$ 的二次范数也为 $O(e^{-c_3 D})$。作用于整份 $g$ 后的逆变换支在 $S$。Plancherel 同时控制 $S$ 外，故
$$
                        \|A_s g_0\|_2\le C e^{-c_4 D}.               \tag{6}
$$

## 统一半径

用 04 [有号窗 (3) 后的小球多项式](../../20261211-scale-information/angle/signed.md)，取覆盖 $I$ 的频率紧环的大球，在其中用 $1-|v-v_0|^2/M$ 作成功率，$M$ 足够大。以次数 $2\lfloor\delta L\rfloor$ 的 Bernoulli 尾多项式 $B$ 把 $f$ 变成 $g=Bf$，$\delta>0$ 固定充分小。在 $U_0$ 内较小的同心球上 $B\ge1/2$，紧环内 $U_0$ 外有 $|B|\le C e^{-c\delta L}$，全局 $|B|\le[C(1+|v|)]^{2\delta L}$。故由 (1) 得 (4) 所需条件，$D$ 为 $L$ 的充分小固定倍。

在 $t=0$ 周围取小圆盘，其上极限对角函数除可能的中心零点外无零点。由边界一致收敛与辩值原理，晚期盘内有固定有限枚零点 $\alpha_j$（按重数计），且
$$
                |F_s(t,t)|\ge c\prod_j|t-\alpha_j|
$$
在较小盘上成立。可用边界下盖对除尽零点后的倒数取最大值。将球取得足够小，按 (6) 在更小球上除 $r_0+\Re\alpha_j$ 的指数窄邻域外仅有指数小的二次范数。覆盖紧环只需有限多枚小球，统一指数，合并各半径并用 (1)，即 (2)。从子列开始只须按极限选择一次覆盖和常数。若 $F_*(0,0)\ne0$，相应球内不必留任何半径。

本论证没有用 $s^{3/2}$ 点态上盖支付体积。只得到 (2) 时，宽度仍可能大于 $1/s$，不能直接用紧支矛盾。
