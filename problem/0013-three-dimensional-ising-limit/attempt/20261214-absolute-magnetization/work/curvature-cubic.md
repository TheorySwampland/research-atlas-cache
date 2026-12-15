# 原始球窗到三阶的交替定号

取[原始球窗稿](curvature-raw.md)的 $w(R)=RQ_R$、$\chi_R,B_R,j_R,u(R)$。下面只增加 [Ising I 在有限分隔面估计之后证明的 $\chi_k/k\lesssim\chi_R/R$，$1\le k\le R$](https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L782-L794)。不用全尺度平方泡下增长，也不用连续场旋转结论。

## 结论

存在固定 $\epsilon>0$，使充分大的实数 $R$ 满足
$$
 \boxed{\quad
 w'<0,\quad w''>0,\quad w'''<0,\qquad
 w w''\ge(2/3+\epsilon)(w')^2,\qquad
 w'w'''\ge(1/2+\epsilon)(w'')^2 .
 \quad}                                                          \tag{1}
$$
撇号都是对原半径 $R$ 求导。特别 $w^{1/3-\epsilon/2}$ 和 $(-w')^{1/2-\epsilon/2}$ 同为严格递减的严格凸函数，斜率传播有不带比较常数的版本
$$
 \boxed{\qquad
 \frac{w(S)u(S)}{w(R)u(R)}
       \le \frac SR\left(\frac{w(S)}{w(R)}\right)^{2/3+\epsilon}
                                      \qquad(S\ge R\gg1).
 \qquad}                                                         \tag{2}
$$
即 $-w'/w^{2/3+\epsilon}$ 递减。下文先让[原始斜率下界](curvature-raw.md#结论)自身加强平方泡上界，从而吸收三阶的格误差，再证明曲率矩的不集中。

## 平方泡的严格上增长

从原始的 $u(R)\ge c j_R$ 及
$$
 \frac{B_k-B_{k-1}}{B_k}
        \le C\frac{k^2 q(k)^2}{B_k}
        \le C\frac{j_k}{k},\qquad q(k)=G(ke_1)
$$
得到
$$
             w(S)/w(R)\le C(B_R/B_S)^a\qquad(S\ge R\ge1)            \tag{3}
$$
某个 $a>0$。确实，固定倍径上 $j,B$ 各自可比，将整步对数增量与积分比较即可。两头不足一步和有限初段用常数支付。

又 $B_k-B_{k-1}\le C w(k)^2$，故用 (3) 后逐步相加，
$$
 \begin{aligned}
 B_S^{1+2a}-B_R^{1+2a}
      &\le C(S-R+1) w(R)^2 B_R^{2a}\\
      &\le C(S/R)B_R^{1+2a}.
 \end{aligned}
$$
第二步用 $R w(R)^2\asymp\chi_R^2/R^3\le C B_R$。因此有固定 $\delta>0$ 使
$$
                  B_S/B_R\le C(S/R)^{1-\delta}.                  \tag{4}
$$
这也是同题的[严格上增长](../../20261211-tangent-uniqueness/rigidity/upper.md)结论。这里 (3) 直接定量地把原始球窗的衰减与平方泡增量联系起来。

令 $a_R=\chi_R/R$。由本页开头所引的分隔面估计，$q(k)\le C a_R/k^2$ 于 $1\le k\le4R$，其中 $k>R$ 用固定倍径比较。代回[原始球窗稿的反射电流式](curvature-raw.md#粗幂下界)，得 $1\le C a_R^2\log(2R)/R$。对任意 $m\ge1$，
$$
 B_R\le B_m+C\sum_{m<k\le R} k^2q(k)^2
       \le C(m^{1-\delta}+a_R^2/m).
$$
取 $m=a_R^{2/(2-\delta)}$，得 $B_R\le C a_R^{1-\gamma}$，$\gamma=\delta/(2-\delta)>0$。特别有某个 $\eta>0$ 使
$$
 j_R=\frac{a_R^2}{R B_R}\ge c a_R^{1+\gamma}/R
           \ge c R^{-1/2+\eta},\qquad
                    \chi_R j_R^3\ge c R^\eta .                   \tag{5}
$$
这是以下三次求导后仍能保留原格严格符号的量级。

## 立方核

取 $t=(8R^2)^{-1}$，$D=t\partial_t$ 和[原始球窗稿](curvature-raw.md#从当前小斜率推开一整段平台)的 $\mathcal B$。它在零端取值为零，$\mathcal B''\ge1$，$\mathcal B(s)/s$ 在零端有界非负，故 $b=\mathcal B'(0+)\in[0,\infty)$。定义正测度
$$
                 \nu(ds)=b\delta_0(ds)+\mathcal B''(s)ds .
$$
存在固定 $c_*>0$ 使
$$
 w(R)=c_*\int (1-R\sqrt{8s})_+^3\,\nu(ds)+E_*(R),\qquad
       |R^k E_*^{(k)}(R)|\le C R^{-2}\quad(0\le k\le3).             \tag{6}
$$
事实上[两宽稿 (6)](curvature-sharp.md#双-laplace-和的原始高斯表示)的格差分余项对 $D^k$，$k\le3$ 仍是 $O(t)$。每个 $D$ 只在高斯上添一个固定的多项式，六阶空间差分误差仍由 $Ct^3e^{-ct|x|^2}$ 上盖。零端有界逆算子保留对误差的这些界，回到格心采样的 Poisson 误差及三个导数仍指数小。代入
$$
 \mathcal B(vt)/(vt)=\int(1-s/(vt))_+\,\nu(ds)
$$
并把[两宽稿的逆核](curvature-sharp.md#正的逆核)作正项换序。对 $z=\sqrt{s/t}\in[0,1]$，
$$
 \frac1{16}\int_{z^2}^1 (v^{-1/2}-v^{1/2})(1-z^2/v)\,dv
                      =\frac1{12}(1-z)^3 .
$$
由此得到 (6)。

## 正测度的局部下界

有固定 $c>0$，使
$$
              \mathcal B''(\lambda s)\ge c\,\mathcal B''(s)
                    \qquad(1\le\lambda\le2,\ 0<s\ll1).            \tag{7}
$$
为证此式，在[正和稿的四次方分解](curvature-sum.md#四次方的分解和奇偶层)中以 $v=e_i$ 或 $e_i\pm e_j$ 作整数法向，$\Gamma=v^\perp\cap\mathbb Z^3$。由该文的交错和及初层误差界，选定足够大的 $C_0$ 后，$\mathcal B''(s)$ 双向可比于一加各方向下式之和
$$
 F_v(s)=\sum_{n\ge4} n^4 e^{-s|v|^2 n^2}
                 \sum_{y\in\Gamma}e^{-s|y|^2}\Delta_{\rm lat}^2G(nv+y).
$$
法向长度和两侧层数只给固定常数。可从一开始用这一 $C_0$，前文的格误差界只改变常数。

对格局部观测 $L_x=(\Delta_{\rm lat}\sigma)_x$，以 $L_{lv+y}$，$l\ge2$，在过零镜面上的反射内积作[轴向转移构造](curvature-axis.md#原轴正谱及横向差分)。平移一步的正性用 $x\cdot v=-|v|^2/2$ 的镜面，观测支撑都在同侧。以 $L_{2v}$ 取联合谱，得到有限正测度 $\mu_v$，使
$$
 \Delta_{\rm lat}^2 G(nv+y)
        =\int z^{n-4}e^{ip\cdot y}\,\mu_v(dz,dp),\qquad 0\le z\le1.
$$
横向的 $\Theta_s(p)=\sum_{y\in\Gamma}e^{-s|y|^2}e^{ip\cdot y}$ 由二维 Poisson 公式满足 $\Theta_{\lambda s}(p)\ge\lambda^{-1}\Theta_s(p)\ge0$。法向则有
$$
 \sum_{m\ge4}m^4e^{-\lambda s|v|^2m^2} z^{m-4}
       \ge c\sum_{n\ge4} n^4 e^{-s|v|^2 n^2} z^{n-4}.
$$
右方每项配给 $m=\max(4,\lfloor n/2\rfloor)$，重数有界，$m\le n$，且 $n\ge8$ 时 $\lambda m^2\le n^2$。有限初段用 $s\le1$。相乘后对 $\mu_v$ 积分，得 (7)。

## 三个斜率矩

记 $z=R\sqrt{8s}$，$T=z/(1-z)$。在 $z<1$ 上令 $\pi_R$ 为 $(1-z)^3\nu(ds)$ 归一所得的概率测度，记 $m_i=E_{\pi_R}T^i$，$0\le i\le3$。令 $W=w-E_*$。因 $s=t>0$ 处无原子，(6) 给出
$$
       \frac{(-1)^i R^i W^{(i)}}{W}
               =\frac{3!}{(3-i)!}m_i\qquad(0\le i\le3).            \tag{8}
$$
我们需要两个严格的矩比较。由 (7)，对 $h=0,1$，
$$
                    m_h m_{h+2}\ge(1+c)m_{h+1}^2.                 \tag{9}
$$
将 $T^h\pi_R/m_h$ 记成 $\Pi$，其均值为 $m=m_{h+1}/m_h>0$。设 $I=\{0.95m\le T\le1.05m\}$。若 $\Pi(I)\le1/2$，则方差至少是 $0.05^2m^2/2$。否则将 $I$ 中的 $s$ 放大为 $\lambda s$，其中
$$
    \sqrt\lambda=1+\frac{1}{4(1+m)},\qquad
    T'=\frac{(1+1/(4(1+m)))T}{1-T/(4(1+m))}.
$$
新点仍有 $z'<1$ 且 $T'>1.1m$，因为 $T'/T\ge1+0.95/4$。又 $(1-z')/(1-z)=1-T/(4(1+m))\ge0.7$。由 (7) 且 $1\le\lambda\le2$，像区间的 $\Pi$ 质量至少是 $c\Pi(I)$，故方差仍至少为 $c' m^2$。$I$ 不含原点，原点质量不影响换元。两种情形给出 (9)。

最后 $W\asymp w\asymp\chi_R/R^2$，由[原始斜率下界](curvature-raw.md#结论)、(5)、(6)、(8)，$m_1\ge c j_R$。用 Jensen 得 $m_i\ge c j_R^i$，$i=1,2,3$。因此将 (8) 的 $W$ 逐项换回 $w$，相对误差至多 $C/(\chi_R j_R^3)=O(R^{-\eta})$。对 $W$ 有
$$
 \frac{WW''}{(W')^2}=\frac{2m_2}{3m_1^2},
 \qquad
 \frac{W'W'''}{(W'')^2}=\frac{m_1m_3}{2m_2^2}.
$$
由 (9) 仍有固定正余量吸收这些相对误差，得到 (1)。由第一项曲率对数积分得到 (2)。

对 $\log R$ 的相对斜率，本页只推出
$$
 \partial_{\log R}u\le u+(1/3-\epsilon)u^2 .
$$
右边仍为正。故这里的严格曲率还没有推出相对斜率最终单调，也没有推出唯一性。
