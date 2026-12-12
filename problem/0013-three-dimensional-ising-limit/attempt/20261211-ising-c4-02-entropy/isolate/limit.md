# 圆盘模群在对数时间窗内的强极限

ising-02（t17d），Lacia。固定[盘的一阶相加 (1)](derivative.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态、单条实际磁切线、增广网和候选前提。增加 12 [实模轨道 (2)](../../20261212-ising-12-scale-flow/cone/orbit.md)、08 [抛物线剖面 (1)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)、t16x [实磁场 (2)–(4)](../../20261211-ising-kac-fold/modular/energy.md)及[楔与平移](../../20261211-ising-kac-fold/modular/wedge.md)的候选输入。所读五篇 Git blob 为 437c660e、3c59628e、7678f385、6df29cc1、b5f69893。08 的输入按[单切线二阶矩 (1)](../review/orbit.md)用于实际切线。本稿将起初只在磁波上的一阶式用于整个物理 Hilbert 空间。未假设整个未来锥标准或盘有几何模群。

## 结果

用[偏心点稿](cap.md)的 $W=\{u<0<v\}$、$D_c=W_c^+\cap W_c^-$、正生成元 $Q=Q_+$，令 $Q_-=\mathsf T Q\mathsf T$，其中 $\mathsf T$ 是时间反射。写
$$
     U(s)=e^{isK_W},\quad U_c(s)=e^{isK_{D_c}},\quad
     V_+(t)=e^{itQ_+},\quad V_-(t)=e^{-itQ_-}.
$$
$U(s)$ 按 $u\mapsto e^{-s}u,\ v\mapsto e^s v$ 推进。对任意固定 $0<B<\infty$，每个物理向量 $\chi$ 满足
$$
  \boxed{\qquad
       \lim_{c\downarrow0}\ \sup_{c e^{|s|}\le B}
       \left\|\left(U(-s)U_c(s)-
                         V_+(c e^{-s})V_-(c e^s)\right)\chi\right\|=0 .
          \qquad}                                                   \tag{1}
$$
同一结论适用于伴随。两个 $V$ 的次序在 (1) 中可互换，因为两参数之积为 $c^2$，对任一子列至多有一个非零极限。这里没有得到 $Q_+,Q_-$ 的强对易性。

特别令 $h=\log(1/c)$。对固定实 $r$，
$$
 \begin{aligned}
       U(-h-r)U_c(h+r)&\ \longrightarrow\ V_-(e^r),\\
       U(h+r)U_c(-h-r)&\ \longrightarrow\ V_+(e^r)
 \end{aligned}                                                      \tag{2}
$$
强收敛，关于有限 $r$ 段一致。令 $r,t$ 分别取固定有限段，还得
$$
  \boxed{\quad
       U(-h-r) U_c(2h+r+t) U(-h-t)
                 \ \longrightarrow\ e^{-i e^r Q_-}e^{-i e^t Q_+}.
      \quad}                                                        \tag{3}
$$
这是第一行与第二行伴随的乘积。右端在代数层次将 $W^+_{e^t}$ 的增广代数送到 $W^-_{e^r}$ 的增广代数。该论断只用单侧抛物线等式。

## 两个相反的模时间端

先令 $\xi=\Psi(f)$ 是固定的实紧支光滑时空磁窗，支在 $W$ 内，$c$ 够小时也在 $D_c$ 内。写 $\eta=\Delta_W^{1/4}\xi$，并令
$$
     w_A(s)=U_A(s)\Delta_A^{1/4}\xi,\qquad
     d\mu(s)=\frac{ds}{\pi\cosh s},\qquad
     \Gamma_A=\|\Delta_A^{1/4}\xi\|^2.
$$
$U_A(s)=e^{is K_A}$，12 实模轨道稿的实参若取相反号，可将 $s$ 换为 $-s$，$\mu$ 不变。对 $V\subset W_0$ 的嵌套实空间和共同的真实输入 $\xi$，该稿 (2) 给
$$
                 \|w_V-w_{W_0}\|_{L^2(\mu)}^2
                                   =\Gamma_V-\Gamma_{W_0}.
$$
下标 $0,+,-,D$ 依次表 $W,W_c^+,W_c^-,D_c$。令 $d_A=w_A-w_0$，上述等距性给 $\Re\langle d_D,d_\pm\rangle_{L^2}=\|d_\pm\|_{L^2}^2$。由偏心点稿 (3)、时间反射和推进协变，
$$
              U(-s)w_\pm(s)
                     =V_\pm(c e^{\mp s})e^{cQ_\pm}\eta .            \tag{4}
$$
$\eta$ 有某固定正参数的两份指数图上盖。因此
$$
                 \|d_\pm(s)\|\le C_f\min(1,c+c e^{\mp s}).
$$
分 $s\ge0$ 和 $s<0$ 即得
$\int\|d_+\|\|d_-\|\,d\mu\le C_f c^2(1+|\log c|)$。故由真实一阶式
$$
   \int\|d_D(s)-d_+(s)-d_-(s)\|^2d\mu(s)
        =\Gamma_D-\Gamma_+-\Gamma_-+\Gamma_0+o(c)=o(c).              \tag{5}
$$
只有这里用了两侧同时的结论。

任取 $c_j\to0$ 和 $s_j$ 满足 $c_j e^{|s_j|}\le B$。可沿子列令 $c_j e^{\mp s_j}\to a_\pm$。对每个固定有限区间的 $r$，$d\mu(s_j+r)/dr$ 的下盖为固定正常数乘 $c_j$。由 (4)–(5)，
$$
       U(-s_j-r)w_D(s_j+r)
               \longrightarrow V_+(a_+ e^{-r})V_-(a_- e^r)\eta
                                      \quad\text{在局部 }L^2(dr).
$$
对零参数用 $V_\pm(0)=1$，这里 $a_+a_-=0$。又 $D_{c_j}$ 穷尽 $W$，所以 $U_{c_j}(r)\to U(r)$ 在有限段强一致，$\Delta_{D_{c_j}}^{1/4}\xi\to\eta$ 强。前者由真空图嵌套强收敛及谱演算，后者对大 $\Delta$ 的谱尾用 $\|\Delta_{D_{c_j}}^{1/2}\xi\|=\|\xi\|$，其余部分同样谱演算。换掉初始向量后，左边可写为
$$
                U(-r) Z_j U_{c_j}(r)\eta,\qquad
                            Z_j=U(-s_j)U_{c_j}(s_j).
$$
比较 $U(-r) Z_j U(r)\eta$ 只差一致趋零量。右边为 $U(-r)Z U(r)\eta$，$Z=V_+(a_+)V_-(a_-)$。两侧乘 $U(r)$ 后得到 $(Z_j-Z)U(r)\eta$ 在局部二次空间趋零。由于 $U(r)\eta$ 连续且两算子范数为一，在 $r=0$ 就有 $Z_j\eta\to Z\eta$。这样取值不要求 $Z_j\eta$ 的推进轨道有共同连续模。

这些 $\eta$ 的复张成在单磁空间稠密。取楔内小窗至点极限便得到全部 $(u,v,y)=(i d,i e,y)$ 的管内磁波，$d,e>0,\ y\in\mathbb R$。在 $a,b,k$ 三频上由两次 Laplace 和横向 Fourier 唯一性，或直接由管内全纯性，可得稠密性。于是 $Z_j\chi\to Z\chi$ 已对全部单磁向量成立。

## 用共同的对易侧推广

固定实紧支光滑磁场 $\Phi(f)$，$\operatorname{supp}f\Subset W$。令
$$
           A_j=Z_j\Phi(f)Z_j^*,\qquad A=Z\Phi(f)Z^* .
$$
按实磁场稿，均取自伴闭包。$A_j$ 从属于楔代数 $\mathcal M(W)$。确实起始磁窗在 $D_{c_j}$ 内，模群保持对应盘代数，再作推进后，区域是
$$
                W^+_{c_j e^{-s_j}}\cap W^-_{c_j e^{s_j}}\subset W .
$$
$A$ 也从属于同一楔，因为 $Z$ 是恒等或一份单侧向内的模平移。各酉固定真空，前节已给
$$
                       A_j\Omega=Z_j\Phi(f)\Omega\to A\Omega .
$$
故对每个 $B'\in\mathcal M(W)'$，$A_j B'\Omega\to A B'\Omega$。要用强预解收敛，还须核对这组向量对极限算子为核。

为此在 $a_+>0$ 时改用共同的稍大区域 $W^+_\delta$，$0<\delta<a_+$。在 $a_->0$ 时相似。直接用固定 $\delta$ 的对易侧尚不能断言它给 $A$ 的核，以下令 $\delta$ 趋近极限。统一记 $a$ 为非零参数，$V$ 为相应的 $V_\pm$，$\mathcal M_t=V(t)\mathcal M(W)V(t)^*$。若 $Z=1$ 则只用 $\mathcal M(W)'$。否则对任意 $0<\delta<a$，$j$ 充分大时对应参数大于 $\delta$，故 $A_j$ 及 $A$ 均从属于 $\mathcal M_\delta$，这里用了 08 的增广剖面等式及实际区域包含。因此有
$$
       A_j B_\delta'\Omega\to A B_\delta'\Omega
                         \qquad(B_\delta'\in\mathcal M_\delta').
$$
任意 $B_a'=V(a)B'V(a)^*$ 可由 $B_\delta'=V(\delta)B'V(\delta)^*$ 强逼近。它们都与 $A$ 强对易，故 $B_\delta'\Omega\to B_a'\Omega$ 在 $A$ 图中成立。对每份固定 $\delta$ 的测试向量，只要求所有充分大的 $j$ 属于 $A_j$ 域。

最后，$\mathcal M(W)'\Omega$ 是 $\Phi(f)$ 的核。取反向楔内固定小菱形，实时间平移一小段仍在反向楔内。该菱形的有界局域元 $B$ 在真空上像稠密。对每个足够小的实时间光滑近似单位 $\chi_\epsilon$，将 $B$ 按 $\chi_\epsilon$ 作平移平均，其真空像为 $\widehat\chi_\epsilon(E)B\Omega$，来自 $\mathcal M(W)'$。在任一固定能量图中，这些像可逼近 $\widehat\chi_\epsilon(E)$ 作用于任意向量的值。再令 $\epsilon\to0$，得在任一固定能量图上的稠密性。由实磁场的能量界及在所有能量幂共同域的本质自伴性，核的断言成立。以 $Z$ 搬运后，得到 $\mathcal M_a'\Omega$ 或 $Z=1$ 时原向量族是 $A$ 的核。

这证明 $A_j\to A$ 强预解收敛。具体地，在刚才共同尾部测试的线性张成上，$(A_j+i)^{-1}(A+i)v\to v$，这些 $(A+i)v$ 的像已稠密，且预解算子统一有界。于是 $e^{i A_j}\to e^{i A}$ 强。对任意固定有限个楔内磁窗的指数酉依次使用，在它们的乘积作用于真空的向量上得到 $Z_j\to Z$ 强。这些向量稠密，因为原磁场网在楔内已经真空循环。由子列选择即证 (1)。伴随结论沿同一子列由极限是酉直接得到。

**范围。** (1) 是每个固定向量的强收敛，非算子范数收敛。没有让向量随 $c$ 作无界推进。式 (3) 中两侧大推进必须按给出的相对组合使用。本稿未将该强极限认作完整 C。
