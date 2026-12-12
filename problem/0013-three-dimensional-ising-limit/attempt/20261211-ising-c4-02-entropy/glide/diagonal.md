# 单磁质量的窄对角带判据

Lacia，`ising-02`。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态，目标为 Comparator C。使用[线性调制稿](cosine.md)及其候选输入，特别是[单条线段式](../../20261211-conformal-locality/light/single.md)、[对数条带](../../20261211-conformal-locality/light/strip.md)、[伸缩选择](../../20261211-conformal-locality/light/selection.md)和[截锥极限](../charge.md)。下文**不要求**[差商稿](divided.md)中的迹双前锥谱、角向仿射性或任何质量密度。没有证明所需的窄带估计。

## 结论

逐条实际切线 $X$ 工作，单位距二点为一。记 $\rho$ 为单磁质量谱，$J$ 为单磁内部等距嵌入，$\Lambda$ 为增广截锥的内部长度。为方便在频率侧求和，写
$$
   B_T=T^{-1}K_X(1/T),\qquad
   d_X(f,g)=\int\overline{f'}g'\,d\rho-
                          \langle\Lambda Jf,\Lambda Jg\rangle .
$$
令 $\mathcal D_X$ 为实对称分布核，即 $\mathcal D_X[\bar f(m)g(n)]=d_X(f,g)$，使用各变量均为偶的 Schwartz 测试。核只在 $m,n\ge0$ 上读，$m,n>0$ 上的紧支测试各自作偶延拓。定义
$$
       H_X[\Phi]= -\frac{1}{32\pi^2}
           \mathcal D_X[(m^2-n^2)^2\Phi(m,n)] .                  \tag{1}
$$
它是磁质量平方在二次型上的二重对易子乘固定系数。给定二幂 $T=2^j$，$j\in\mathbb Z$，$0<\epsilon\le1/8$，置
$$
 \begin{aligned}
      h_{X,T}(\epsilon)
       &=\frac1{T^2 B_T}\sup_{\Phi}|H_X[\Phi]|,\\
     \operatorname{supp}\Phi
       &\subset\{T/4\le m,n\le5T,\ |m-n|\le\epsilon T\},\qquad
       \max_{a+b\le6}(\epsilon T)^{a+b}
                        \|\partial_m^a\partial_n^b\Phi\|_\infty\le1 .
 \end{aligned}                                                      \tag{2}
$$
上确界用光滑紧支测试。若在每枚实际切线上
$$
 \boxed{\quad
  \sup_{T,\epsilon}\frac{h_{X,T}(\epsilon)}\epsilon<\infty,
       \qquad
  \lim_{\epsilon\downarrow0}\frac{h_{X,T}(\epsilon)}\epsilon=0
                                  \quad\text{对每个固定 }T ,
       \quad}                                                       \tag{3}
$$
则完整 Comparator C 成立。只取二幂 $\epsilon$ 也足够。第一项的常数可依赖 $X$，第二项不要求关于 $T$ 一致。

特别地，若 $H_X$ 在某段 $|\log(m/n)|<c_X$，$m,n>0$，上为零，则这枚切线符合 (3)。若 $H_X$ 在规定的窄带内是局部测度，可用该带总变差替换 (2) 的上确界。主条件允许一般分布。它对沿对角线的各阶奇性有实质要求，不能由一个 $L^2$ 算子范数上盖代替。

## 一般切线上的核

严格滑动幂给 $B_{CT}\asymp_C B_T$，$B_T\le C(T^{2\alpha-1}+T^{2\beta-1})$，其中 $1/2<\alpha\le\beta<3/4$，且 $\rho([0,T])\le C B_T$。$\mathcal D_X$ 的实性由[单条公式](../../20261211-conformal-locality/light/single.md)的实磁结构，或先在两实 Gaussian 上取值再用偶 Hermite 稠密性。对支在 $[0,6]^2$ 的分变量偶测试 $\Psi$，
$$
       |\mathcal D_X[\Psi(m/T,n/T)]|
                    \le C T^{-2} B_T\|\Psi\|_{C^6}.               \tag{4}
$$
为此令 $f_a(m)=\chi_0(m/T)\cos(a m/T)$，$\chi_0$ 是固定偶光滑紧支函数。在质量 $L^2$ 中有
$$
   \|f_a'\|+\|\Lambda J f_a\|
                \le C(1+|a|) T^{-1}\sqrt{B_T}.
$$
第一项直接成立。将 $\widehat\chi_0$ 在频率侧平滑分为单位段和 $2^l$ 段，$l\ge1$。相应的原函数有 $C_N 2^{-Nl}(1+|x|)^{-N}$ 上盖，乘余弦后 Fourier 支撑半径至多 $C(2^l+|a|)/T$。由[单磁余弦支撑 (2)](../../20261211-conformal-locality/light/scalar.md)、质量段求和及 $\Lambda$ 闭性得第二项。对 $\Psi$ 用稍大盒内的双余弦级数，再乘两份 $\chi_0$，其在 $[0,6]$ 上取一。系数乘 $(1+|a|)(1+|b|)$ 仍可绝对求和，得 (4)。该式也给 (2) 在每个固定相对宽度上的统一有限上盖。

核 (1) 与线段的关系可直接从单条公式得到。以 $D=wm^2+(1-w)n^2$ 记，则
$$
      r\Lambda_{X,a}(r,rw)
             =8\pi^3 H_X[e^{-r\sqrt D}/\sqrt D],
                                    \qquad 0<w<1 .                  \tag{5}
$$
为避免在 $m=n=0$ 读取非光滑测试，右边按
$$
    \frac1{2\sqrt\pi}\int_0^\infty
        l^{-3/2} e^{-r^2 l} H_X[e^{-D/(4l)}]\,dl
$$
定义。确实 $\partial_w^2 e^{-D/(4l)}=(m^2-n^2)^2 e^{-D/(4l)}/(16l^2)$，代入该稿 (1) 的 $-\partial_w^2 P_X$ 即是 (5)。换序由该稿 Gaussian 图界及内紧 $w$ 上 Cauchy 估计，或用 (4) 在尺度 $\sqrt l$ 加其外侧二幂段求和。后法给 $|H_X[e^{-D/(4l)}]|\le C_w l B_{\sqrt l}$。这也验证 (5) 在两端收敛。

对偶 Schwartz 函数 $f$，还可写
$$
    d_X(f,f)=16\pi^2\lim_{N\to\infty}H_X\left[
       e^{-(m^2+n^2)/N^2}
            \left|\frac{f(m)-f(n)}{m^2-n^2}\right|^2\right].        \tag{6}
$$
事实上令 $\chi_N=e^{-m^2/N^2}$，代回 (1)，右侧未取极限时等于
$d_X(\chi_N f,\chi_N f)-\Re d_X(\chi_N,\chi_N |f|^2)$。
$\|\chi_N'\|+\|\Lambda J\chi_N\|\to0$ 由[单磁 Gaussian 上盖 (3)](../../20261211-conformal-locality/light/scalar.md)，另外两份含 $f$ 的测试在偶 Schwartz 拓扑下收敛。若有[差商稿](divided.md)的额外假设，则 (1) 还等于其中的 $A+(m^2+n^2)B/2$。把该稿 (1) 的极化式代入本页 (1) 检查张量测试即可。

### 光面迹的读法

作为补充，取 08 的[单磁预解波](../../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)和[有序光面迹 (2)、(7)](../../20261211-ising-c4-08-even-spectrum/charge/flux.md)为候选前提。用 $L=M^2$ 表内部质量平方，$\mathcal J_X$ 为该端的内部压力型。对任意偶 Schwartz 测试 $f,g$，
$$
 \begin{aligned}
   32\pi^2 H_X[\bar f\otimes g]
      &=\mathcal J_X(Jf,Jg)\\
      &=\langle\Lambda L^2 Jf,\Lambda Jg\rangle
         -2\langle\Lambda L Jf,\Lambda L Jg\rangle
         +\langle\Lambda Jf,\Lambda L^2 Jg\rangle
         +8\langle Jf,LJg\rangle .
 \end{aligned}
$$
式 (1) 中真实长度项逐项展开即可，导数项的贡献是
$-\partial_m\partial_n(m^2-n^2)^2|_{m=n}=8m^2$。这些测试乘上 $m^4$ 后仍在所需的长度图中。按 08 图公式，$\mathcal J_X$ 即 $8b\mathcal P_X$ 在任一单位外部正紧光向动量带、紧横动量光滑波上的配对。只需真实截锥模差的角标，未换成任意两态间无截断的零动量积分。由此 (3) 是该压力压到单磁扇区、再限于两质量接近时的估计。08 单磁预解稿 (1) 对应 (6) 在 $f=(m^2+q)^{-1}$ 的参量极化，本文的窄带条件另外只需该核在对角附近的读数。

## 在一段质量上取频率平均

以下给 (3) 的关键推论。取 $\omega\in C_c^\infty(1,2)$，非负且积分一。记 $x=m/T,y=n/T$。在 $1\le\sqrt{x^2+y^2}\le4$ 上取实对称核 $\Psi_V(x,y)$，光滑、分变量偶，$V\ge1$。设有振幅上盖 $E>0$，满足
$$
 \begin{aligned}
     \|\Psi_V\|_{C^k}&\le C_k E V^k,\qquad 0\le k\le8,\\
     \|\Psi_V(t,t)\|_{C^6(dt)}&\le C E,\\
     |\partial^k\Psi_V(x,y)|&\le C_k E\,\delta^{-k}\qquad
          (|x-y|\asymp\delta,\ \delta\ge V^{-1},\ 0\le k\le6)
 \end{aligned}                                                      \tag{7}
$$
最后一项 $\partial^k$ 取任意总阶 $k$ 的偏导数。所读函数包含支在该环上的固定光滑截断。若 (3) 成立，则
$$
    |\mathcal D_X[\Psi_V(m/T,n/T)]|
                  \le C_X T^{-2} B_T E V,
   \qquad
    |\mathcal D_X[\Psi_V(m/T,n/T)]|
                    =o_{X,T}(T^{-2}B_T E V)
                      \quad(V\to\infty).                          \tag{8}
$$
第二式对满足共同常数 (7) 的所有核一致。

在正象限减去
$$
          \chi(x-y)\,\Psi_V((x+y)/2,(x+y)/2)
$$
并作分变量偶延拓，其中 $\chi$ 是实偶紧支光滑窗，在零附近为一，支撑足够小。减项由 (4) 支付 $C T^{-2} B_T E$。新核 $Q$ 对称，在对角值和法向一次导数均为零。其离开固定窄带的部分也用 (4)。在该带内 $x+y$ 离零，故
$$
             Q/(x^2-y^2)^2
$$
为光滑函数。按 $|x-y|$ 用光滑分割取宽度 $\epsilon=2^{-l}/8$ 的二幂环，最后一层保留 $|x-y|\le\epsilon_*\asymp V^{-1}$ 的整段。所有窄带都在 (2) 的正内盒，且各片支在各自 $|x-y|\le\epsilon$ 内。对 $V$ 小于固定常数直接用 (4)。每层商的 (2) 缩放前六阶上盖至多 $C E\epsilon^{-2}$。外环由 (7)，整段由 $Q$ 的二阶 Taylor 余项、至多八阶导数界及 $\epsilon_* V\asymp1$。于是 (1) 给
$$
     |\mathcal D_X[\Psi_V(m/T,n/T)]|
           \le C T^{-2} B_T E
            \left(1+\sum_{\epsilon_*\le\epsilon\le1/8}
                                  \epsilon^{-2}h_{X,T}(\epsilon)\right).
$$
和式只取二幂，(3) 第一项使括号为 $O_X(V)$，第二项使每个固定 $T$ 的括号为 $o_{X,T}(V)$，证 (8)。

## 一般二点的线性相位

对[余弦稿](cosine.md)中的 $G\in\mathcal A$，取
$$
      \Phi_R(m,n)=\Re\int\omega(t)
           \overline{f_{Rt,G}(m)} f_{Rt,G}(n)\,dt .
$$
取二幂 $T_0\asymp1/R$，$RT_0\ge1$。按 $\sqrt{m^2+n^2}$ 分解为 $\lesssim T_0$ 的一片和 $T\ge T_0$ 的二幂环，光滑截断支在 (4)、(7) 的范围。最内片包含原点，只作一次估计。由 $G(0)=0$，它在 $T_0$ 单位的 $C^6$ 上盖为 $C T_0^2$，故 (4) 给 $O(B_{T_0})$。

在 $T$ 环用 $V=RT$，可取任意固定大 $N$ 使 (7) 成立，振幅为
$$
             E_T=C_N\min(T^2,T^{-N}).
$$
确实只有 $\widehat\omega(\pm V(x-y))$ 与 $\widehat\omega(\pm V(x+y))$ 两种因子。前者在对角为常数，后者在该环上迅降，远离对角的缩放导数界同理。$T$ 大端至少一份 $G$ 离零迅降，吸收另一槽的有限阶导数所付的尺度幂。故 (8) 除以 $R$ 后的逐环上盖为 $C_X B_T E_T/T$，对全部二幂 $T$ 可和，且固定 $T$ 时趋零。得到
$$
          \lim_{R\to\infty}\frac1R\int\omega(t)
                          d_X(f_{Rt,G},f_{Rt,G})dt=0.                \tag{9}
$$
同[余弦稿 (2)](cosine.md)的带边比较，右侧的两个对角项趋于
$2\int t\omega(t)dt\ \Im\int\bar G G'd\rho_e$，$\rho_e$ 为偶延拓。最高次交叉项在平均后由 $C R\int |G(m)G(-m)|(1+Rm)^{-3}d\rho(m)$ 控制，因 $G(0)=0$ 趋零。低次项同样趋零。于是 $-\Im\int\bar G G'd\rho_e\ge0$，按该稿的正尺度混合得到[条带式 (4)](../../20261211-conformal-locality/light/strip.md)。

## 纯幂二点的二次相位

固定 $K_X(r)=r^{-2d}$ 的切线，$\delta=d-1/2>0$，则 $B_T=T^{2\delta}$。固定 $r>0,b>0,S\ge2$，写 $f_t(m)=\exp(-(r+iSt)m^2/(4b))$。将上节 $\Phi_R$ 中的两槽换成 $f_t$，相位平均的核为
$$
      e^{-r(m^2+n^2)/(4b)}\Re\widehat\omega(S(n^2-m^2)/(4b)).
$$
取 $T_0\asymp\sqrt{b/S}$ 的二幂，$ST_0^2/b\ge1$。最内片 $T_0$ 由 (4) 支付 $C_r T_0^{-2}B_{T_0}$，除以 $S$ 后为 $O_r(b^{\delta-1} S^{-\delta})$。外环取 $V=ST^2/b$ 和 $E_T=C_r e^{-c_r T^2/b}$。因 $x+y$ 在正象限的该环上有正下界，(7) 同样成立。按 (8) 除以 $S$，每片上盖
$$
                C_{X,r} b^{-1} T^{2\delta}e^{-c_r T^2/b}
$$
对二幂求和至多 $C_{X,r} b^{\delta-1}$。每个固定 $T$ 的相应项趋零。另乘 $\sqrt b e^{-2rb}$ 可积，故
$$
       \lim_{S\to\infty}
          \frac1S\int\omega(t)\,dt\int_0^\infty
                  \sqrt b e^{-2rb} d_X(f_t,f_t)\,db =0.             \tag{10}
$$
如[余弦稿 (4)](cosine.md)的证明，非固定的纯幂二点切线上，至少某个 $r$ 使内积分在每个充分大的 $St$ 都不小于 $c_r St$。与 (10) 矛盾，故这样的切线必须有整场尺度律。这里只需截锥极限，无须在小质量端套用单一的线性余弦估计。

## 选择与尚缺的量

(9) 和条带稿 (4)–(7) 给两端聚点的纯幂二点，(10) 给纯幂二点到全场的步骤。故按[逐条选择第二步起](../../20261211-conformal-locality/light/selection.md#第二步非固定轨道的维数严格下降)及[原格回归](../balance/return.md)排除非固定轨道，再用 07 的有限阶共轭及上游得到 Comparator C。

最直接的未证项是 (3)。$H_X$ 是从单磁内部长度的压缩得到的核。即使在另一份附加假设下能用[迹质量核](divided.md)表示它，也没有理由将一般有界算子核视为对角上有连续密度。只需排除固定尺度线上分布质量达到一次宽度的情形，还要在变化的质量尺度间保留 (3) 第一项或足够可和的代替。
