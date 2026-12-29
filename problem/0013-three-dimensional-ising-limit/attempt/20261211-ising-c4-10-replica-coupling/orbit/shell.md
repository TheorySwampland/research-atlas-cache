# 一阶能量的径向壳判据

ising-10，Lacia。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用[精确通量](envelope.md)、[几何平均位置](geometric.md)、[带边系数](flow.md)，t16y [弱极限 (1)–(5)](../../20261211-scale-rigidity/sphere/residue.md)、[角平均 (1)–(5)](../../20261211-scale-rigidity/sphere/average.md)、[正高度检验 (5)–(7)](../../20261211-scale-rigidity/sphere/angle.md)、[径向亏损](../../20261211-scale-rigidity/lacunary/defect.md)，07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及各自的候选输入。下文只核本次缩放中会影响取等的常数，没有独立通审上游。

## 壳上的读数

对每枚实际切线 $Y$ 取 $K_Y(1)=1$，$v$ 是半径一的单位递增非真空首态，$\lambda=\lambda_Y>1$ 为首谱。记 $m_Y(p)$ 为[通量稿 (1)–(3)](envelope.md)的非增函数。它是物理能量的径向密度除以 $p U_\lambda(p)^2$，用
$$
              pU_\lambda(p)^2=e^{-2p}p^\lambda(1+O(1/p)).
$$
特别可用右侧的首项代替分母而不改变以下判据。$b(Y)$ 是单位首态的带边系数。令 $\psi=(\log\Gamma)'$，取
$$
   c_\lambda=\exp\big(\tfrac12\psi(\lambda/2)\big),\qquad
   \mathcal J_Y(p)=
         \frac{2^\lambda\Gamma(\lambda/2)}{2\sqrt\pi}\,
         c_\lambda^\lambda\,
         \frac{K_Y(c_\lambda/\sqrt p)}{\sqrt p}\,m_Y(p) .
$$
则有
$$
 \boxed{\quad
     \text{完整 Comparator C}
       \quad\Longleftrightarrow\quad
     \limsup_{p\to\infty}\ \sup_{Y\text{ 实际切线}}
                   \frac{\mathcal J_Y(p)}{|b(Y)|^2}\le1 .
        \quad}                                                       \tag{1}
$$
分母零约定为正无穷。$p$ 也可以只取正整数，或任意预定 $p_j\uparrow\infty$ 且 $p_{j+1}/p_j\to1$。这是因为 $m_Y$ 非增，$|rK'_Y(r)|\le C K_Y(r)$ 一致，能从左邻点向右补齐。**尚未证明 (1) 的右侧。** 本页不假设首谱落在磁幂范围，不要求先有一枚固定点。

若需全在真面实读数上测试，可用
$$
 b_p(Y)=(1-\theta^2)^{\lambda/2}\langle \xi(0),e^{\theta P}v\rangle,
                      \qquad \theta=1-1/p .
$$
它可由 $v$ 和面磁点的实水平平移配对，在开管内解析延拓求得。把比值换成 $(\mathcal J_Y(p)+p^{-1/2})/|b_p(Y)|^2$，判据仍等价。确实 $b_p=b+O(p^{-(5/4-\beta)})$ 一致，$\beta<3/4$。若 $b$ 有零，后一比值在该切线上发散。否则紧性与连续性给 $|b|$ 的统一正下盖。小正项只防止分子和分母同时趋零时误判。

## 规范与必要性

若有 C，按 t16y [反向首态公式](../../20261211-scale-rigidity/sphere/bound.md#必要性与反向代价)及其上游，唯一切线上 $K(r)=r^{-\lambda}$，$v=2^{\lambda/2}u_1,\ |b|^2=2^\lambda$，其中 $u_t$ 为正高度磁点预测。由磁谱
$d\rho(m)=m^{\lambda-2}dm/(2\pi\Gamma(\lambda-1))$，式 (1) 的径向能量除以 $p$ 为
$$
     2\pi\,2^\lambda\!\int_0^\infty e^{-2\sqrt{p^2+m^2}}\,d\rho(m)
       \ \sim\ \frac{2\sqrt\pi}{\Gamma(\lambda/2)}
                                e^{-2p}p^{(\lambda-1)/2} .
$$
取 $m=\sqrt p\,z$ 即得，去掉 $e^{-2p}$ 后指数由 $C e^{-c\min(z^2,z)}$ 控制。常数用 Gamma 倍角公式。所以 (1) 取等，特别这里的密度是 $A$ 的能量而非角均后的单轴谱。

## 从壳到长度热核

反过来设 (1) 右侧成立。先得到 t16y 弱极限稿 (1) 的历史上盖。对小 $s>0$ 和所有 $Y$，按通量稿 (5)，
$$
               s^\lambda K_Y(\sqrt s)
                        \|e^{(1-s)P}v\|^2\le C.                     \tag{2}
$$
确实 $p$ 在固定段时只用单位范数和 $\lambda>1$，在高段用 $n(p)\le U_\lambda(p)^2m_Y(p)$、$I_0(x)\le C e^x/\sqrt x$ 及 (1)。令 $x=sp$，剩余上盖为
$$
         C\int_0^\infty x^{\lambda-1}e^{-2x}
                        \max(x^{-\alpha},x^{-\beta})\,dx .
$$
这里 $c_\lambda$ 在正紧段，$1/2<\alpha\le\beta<3/4$ 为滑动幂，$b$ 连续有界。所以上盖可取共同常数。

取任意固定实际切线 $X$，令
$$
   r=(\epsilon^{-1}+\epsilon)/\sqrt2,\quad s r^2=1+\epsilon^2,\quad
     Y=X_{[r]},\quad Y\to Y_*,\quad d=\lambda_{Y_*},
            \quad b_*=b(Y_*)\ne0,\quad c=c_d
$$
沿 $\epsilon\downarrow0$ 的任一收敛子列。按 t16y 弱极限稿给出的真实空间中弱极限 $Z$，以 $q>0$ 表光动量，$k$ 表横动量，外测度 $dq\,dk/q$。有
$$
   Z(q,k)=e^{-q-k^2/(2q)}q^{(d-1)/2}V(q),\qquad
      \|V(q)\|^2=\int_{[0,\infty)}e^{-q S^2}\,d\|C_S\|^2 .
$$
$C_S$ 是该稿 (3) 的长度初值在 $[0,S]$ 上的截断，包括零处的可能跳量。

只需 t16y 径向亏损稿中的 $H\le R$。依其[径向规范](../../20261211-scale-rigidity/lacunary/profile.md)，可取 $m_Y$ 代替该稿 $R_Y$，两者的比值因子为 $1+O(1/p)$。其极限 $R(q)$ 用 $m_Y(r^2q)/(2\pi rK_X(r))$。由
$$
       K_Y(c_\lambda/(r\sqrt q))=K_X(c_\lambda/\sqrt q)/K_X(r)
$$
及 (1)，在 $q$ 的每一正紧段上得到
$$
 \boxed{\quad
        \|V(q)\|^2\le
         \frac{|b_*|^2}{2^d\sqrt\pi\,\Gamma(d/2)c^d}\,
                      \frac{\sqrt q}{K_X(c/\sqrt q)} .
       \quad}                                                       \tag{3}
$$
先在几乎处处取限，左边的连续性使它处处成立。这里未将弱收敛当成范数收敛。固定 $X$ 即够，也不需要已知径向差的单调性。

## 只剩一个 Gamma 变量

取 $2\alpha\le e\le2\beta$。沿用 t16y 角平均稿参数为 $e$ 的 Bessel 窗 $F_S^{(e)}$、长度幂 $n_e(S)$、嵌入 $I$ 和零点常数 $\mathfrak c_e=1/(\sqrt{2\pi}\,2^{e/2}\Gamma(e/2))$。定义
$$
        F_e(x)=\exp(e x)K_X(\exp x),\qquad
        h_e(\log S)=\frac{\|I F_S^{(e)}\|^2}{n_e(S)} .
$$
这两函数满足[几何平均位置](geometric.md)的一切增长及连续性条件，也满足 (1) 首式，见 t16y 正高度检验 (5)。为同一份长度初值 $C$ 用不同的 $e$，按该稿 (6) 前的零点评估，
$$
       \|C_S\|^2\ge |b_*|^2
         \frac{\mathfrak c_d^2}{\mathfrak c_e^2}
                              \frac{n_e(S)}{h_e(\log S)} .
$$
不先对光动量取平均。用 $2qS e^{-qS^2}dS$ 积分，左侧由 Tonelli 恰是 $\|V(q)\|^2$。因
$n_e(S)/\mathfrak c_e^2=2^e\Gamma(e/2)^2 S^{e-1}/\Gamma(e)$，令 $x=\log(c/\sqrt q)$、$z=qS^2$，按 Gamma 倍角得
$$
       \|V(q)\|^2\ge
         \frac{|b_*|^2\Gamma(e/2)}
                    {2^d\sqrt\pi\,\Gamma(d/2)^2}
            q^{-(e-1)/2} H_e(1/h_e)(x),                            \tag{4}
$$
$H_e$ 是几何平均稿用的 $\tfrac12\log T_{(e+1)/2}-\log c$ 的分布。由 (3)–(4) 得到
$$
   \boxed{\qquad
          c^{d-e}\frac{\Gamma(e/2)}{\Gamma(d/2)}
                              F_e H_e(1/h_e)\le1 .
          \qquad}                                                   \tag{5}
$$
$x$ 取遍全轴，而且 $d$ 始终是同一末端的首谱。几何平均稿 (1) 给 $d\in[2\alpha,2\beta]$ 及 $F_d=h_d=1$。尤其 $K_X(R)=R^{-d}$。在 $e=d$ 的 (3)–(4) 间有等号，故
$$
             \|V(q)\|^2=
         \frac{|b_*|^2}{2^d\sqrt\pi\,\Gamma(d/2)}q^{-(d-1)/2} .
$$
积分 $dq\,dk/q$ 得 $\|Z\|^2=(2\sqrt2)^{-d}|b_*|^2$，正是 t16y 角平均 (1) 的取等。依其长度交织及整场选择，$X$ 的全部磁律有尺度律。任意 $X$ 都如此，故由 07 固定点选择接到[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，保留全正实格距、全部混合矩和非零弱切线的单位变化结论。

[通量 (3)](envelope.md)只说明 $m_Y(p)$ 降。即使 $m_Y(\infty)=0$，(1) 中 $K_Y(c_\lambda/\sqrt p)/\sqrt p$ 的增长仍须由 $m_Y(p)$ 的定量衰减支付。还没有从首态的实际梯度证明该估计。
