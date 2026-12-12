# 去掉一条外腿的连通四点集中在最近标记对的尺度

沿用[单腿源荷稿](charge.md)的 $G,D,q$ 与最大范数。取三个不同的格点 $a,b,c$，令 $a,b$ 为最近的一对，$\ell=|a-b|\ge1$，$R$ 为三点直径。于是 $|a-c|,|b-c|\asymp R$。记
$$
 \begin{aligned}
 U(x)&=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_x),\qquad
 \rho=D*U,\\
 M&=G(a-b)+G(a-c)+G(b-c)-\lambda_{\{a,b,c\}}.
 \end{aligned}
$$
其中 $\lambda$ 为[奇块投影][odd]。全尺度平方泡和双侧严格滑动界成立时，下列常数对 $\ell/R$ 一致。存在固定 $\nu>0$ 使
$$
 \begin{aligned}
  U&=G*\rho,\qquad
    c_0 q(R)\le M=\sum_x\rho(x)\le\sum_x|\rho(x)|\le C q(R),\\
  \sum_{|x-a|>u}|\rho(x)|&\le C q(R)(\ell/u)^\nu\qquad(u\ge\ell),\\
  \sum_{|x-i|\le u}|\rho(x)|&\le C q(R)(u/\ell)^\nu
                       \quad(i\in\{a,b,c\},\ 1\le u\le\ell),\\
  |M-G(a-c)-G(b-c)|&\le C q(R)(\ell/R)^\nu .                        \tag{1}
 \end{aligned}
$$
这把普通三标源荷稿的 $A_I\asymp q(\ell)$ 改成了 $q(R)$，并定位了总变差。特别地，当 $\ell/R\to0$ 时，在以 $R$ 作单位的坐标中，$\rho/G(a-c)$ 趋向落在 $a$ 处的两倍单位原子。这里允许 $\rho$ 有正有负。

## 远端系数

令 $d=d(x)=1+\min_i|x-i|$，$i$ 遍历三标。换源上盖给
$$
             0\le U(x)\le C q(R)\,q(\max\{\ell,d\}).                \tag{2}
$$
的确，取配对 $ac,bx$ 和 $bc,ax$ 中的较小项。若 $c$ 是距 $x$ 最近的标且 $d\le R/8$，还可用 $C q(R)^2$ 上盖。写
$$
       V(x)=U(x)-G(a-c)G(x-b)-G(b-c)G(x-a)
             =-\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_x).
$$
由[偶组融合][odd]，可取固定 $0<\gamma<1$，使
$$
       |V(x)|\le C q(R) q(d)
                  \min\left\{1,\left(\frac{\ell}{\min\{d,R\}}\right)^\gamma
                           \right\}.                               \tag{3}
$$
在 $c$ 最近且 $d\le R/8$ 时，可直接用 $Cq(R)^2(\ell/R)^\gamma$。这是因为两组 $ab$ 和 $cx$ 相隔 $\asymp R$。在没有尺度间隙的情形均由两种交叉配对上盖。

按[源荷稿 (1)](charge.md)，$U=G*\rho$，总量为 $M$，且 $U(x)/G(x-a)\to M$ 于无穷远。由 (2)、(3)，$M\le C q(R)$，并有 (1) 末式。反向用[四个指定端点的二阶矩式][pointwise]，取 $r=|x-a|\ge16R$，测试环为 $a+Q_{4R}\setminus(a+Q_{3R})$。三条腿在环上可比于 $q(R)$，第四条可比于 $q(r)$。故该稿 (pointvisit) 左端至少 $c R^3 q(R)^3 q(r)$，右端至多
$$
                  C\sqrt{U(x)}\,\sqrt{R^3 q(R)^3q(r) B_{8R}}.
$$
用 $B_{8R}\lesssim R^3q(R)^2$ 并送 $r\to\infty$ 得所需下盖。

令
$$
                   V_\infty(x)=V(x)-
                   [M-G(a-c)-G(b-c)]G(x-a).
$$
对某个 $0<\beta<1$ 有
$$
          |V_\infty(x)|\le C q(R)q(d)\min\{1,(\ell/d)^\beta\}.       \tag{4}
$$
在 $d\le 64R$ 时这由 (3) 和总量界直接给出。$d>64R$ 时，(3) 给相对上盖 $C(\ell/R)^\gamma$。另由[奇块投影 (3)][odd]与[单步梯度][gradient]，$U(x)-M G(x-a)$ 的绝对值至多 $C q(\ell) q(d)(R/d)^\gamma$，把两条显式腿调整后对 $V_\infty$ 同样成立。故相对上盖也可取 $C(R/\ell)^2 (R/d)^\gamma$。对两界作小权重几何插值即得 (4)。

## 活动点差分中的远标

本节证明对任意小 $\epsilon>0$，$w$ 属于[差分稿](difference.md)的九个方向，$s=s_w(x)$，$1\le h\le c_1s$ 为整数时有
$$
       |L_{hw} U(x)|
        \le C_\epsilon q(R) q(d)
                     (d/s)^\epsilon(h/s)^{2-\epsilon}.             \tag{5}
$$
对 $V,V_\infty$ 同样成立，因为显式腿的系数都至多 $C q(R)$，而 $G(x-i)$ 在距 $i$ 固定比例的邻域内任一二阶差分有 $C q(|x-i|)/|x-i|^2$ 上盖，证明同[单步梯度][gradient]，多乘一个频率因子即可。这里和下文 $c_1$ 可选为小的固定常数。

先记归一单位 $Q=q(R)q(d)$。由[差分稿 (2)](difference.md)和显式腿的差分界，在 $x$ 附近半径 $c_2s$ 的窗口内，$U,V$ 的 $N$ 阶前差分均至多
$$
      C_N Q s^{-N}\left(\frac{R+d}{s}\right)^4(R/\ell)^2.          \tag{6}
$$
其中取 $c_1$ 充分小于 $c_2$。对总幅度上盖 $Q b$，由[离散插值 (4)](difference.md#插值与去掉直径损失)，先控制单位二阶差分再逐点相加，得
$$
   |L_{hw}|\ \le\
       C_N Q(h/s)^2 b^{1-2/N}
        \left[\left(\frac{R+d}{s}\right)^4(R/\ell)^2\right]^{2/N}. \tag{7}
$$
左边表示所测函数的二阶差分。以下逐情形选择幅度和 $N$。

* 若 $c$ 最近且 $d\le R/8$，用 $V$，可取 $b=C(d/R)(\ell/R)^\gamma$，由 (3) 后面的较强界。取 $N$ 大使两种比例的正损失都被该幅度吸收，余下 $(d/s)^{8/N}$ 即可。
* 设 $D_*=\max(d,\ell)$。若 $R\le C_0D_*$，其中 $C_0$ 为充分大固定数，分两种情形。当 $d<\ell$，用 $U$ 及 (2) 的 $b=C d/\ell$，因 $R/\ell$ 有界可用 (7)。当 $d\ge\ell$，用 $V$ 和 (3) 的 $b=C\min(1,(\ell/\min(d,R))^\gamma)$。此时 $R/\ell\le C_0\min(d,R)/\ell$，亦可用 (7)。
* 余下 $R>C_0D_*$，$x$ 靠近 $a,b$ 中的一点。此时需去掉可能任意大的 $R/D_*$ 损失。固定大数 $B$，令 $P=C_0 D_*(d/h)^B$。若 $R\le P$，保留 $c$。若 $R>P$，把 $c$ 换为一枚 $c'$，距 $a$ 及在 $w$ 方向上的投影间距都为 $\asymp P$。可沿与 $w$ 不正交的坐标方向放置。前两标、$d$ 及原投影间距下界均保留。为比较两份函数，先分别除以 $G(a-c)$ 和 $G(a-c')$。对整个小窗口中的 $y$，用 $aby$ 作内奇块并用[奇块投影 (3)][odd]。其 $A_{aby}\lesssim q(\min(d,\ell))$。外腿从 $c$ 换成 $c'$ 后，归一 $U$ 或 $V$ 的差至多
$$
       C q(d)\left(\frac{D_*}{\min(d,\ell)}\right)^2
                    (D_*/P)^\gamma .                               \tag{8}
$$
显式配对中 $G(y-c)/G(a-c)$ 与 $G(b-c)/G(a-c)$ 的变动至多 $C D_*/P$，由[单步梯度][gradient]。若 $d<\ell$，取 $U$，(2) 另给差至多 $C q(d)d/\ell$。若 $d\ge\ell$，取 $V$，(3) 另给差至多 $C q(d)(\ell/d)^\gamma$。两种情形均能把 (8) 与此小量插值，以小固定权重使用 (8)，再固定充分大的 $B$，使差至多 $C q(d)(h/d)^3$。此上盖直接适用于所测二阶差分的误差。

对保留或替换后的远标，$R$ 在 (7) 中至多为 $C P$。$d<\ell$ 时仍用 $U$ 的幅度 $C d/\ell$，$d\ge\ell$ 时仍用 $V$ 的幅度 $C(\ell/d)^\gamma$。取 $N$ 比 $B/\epsilon$ 及 $1/\gamma$ 充分大，吸收 $\ell/d$ 或其倒数的损失后，(7) 相对于 $Q(h/s)^2$ 的额外因子至多
$$
                       C_N (d/s)^{8/N}(d/h)^{12B/N}.
$$
这里已按远腿的归一因子换回原单位。把 $d/h=(d/s)(s/h)$ 分开即可证明 (5)。若 $s$ 不超过依赖 $N$ 的固定常数，直接由 (2) 处理。长步 $h$ 的自由度使替换距离依赖所测步长，避免了把格距损失留在求和中。

## 求和

令 $s(x)$ 为第二小投影间距，见[差分稿末段](difference.md#只在两个方向同时靠近投影时付费)。在 $x$ 的 $c_1s(x)$ 邻域里，(5) 对三个坐标方向都成立，$s$ 换成 $s(x)$。仍用该稿的恒等式，把其中每个步长同时乘以 $h$，相应平移也改为 $h$ 步。

以 $i$ 为最近标，$d\le d(x)<2d$ 为二幂壳。对任一小量 $\zeta\le1$，若候选函数 $V_0$ 在 $|y-x|\le c d$ 内由 $C Q\zeta$ 上盖，并有
$$
     \sum_{|y-i|\le v}|V_0(y)|
          \le C q(R)\chi_v\,\zeta(v/d)^\beta\qquad(v\ge d),
$$
则按[源荷稿的三段求和](charge.md#逆核的三段求和)，取 $\epsilon>0$ 使 $p_++2\epsilon<2$，可得
$$
        \sum_{\text{该壳}} |D*V_0(x)|\le C q(R)\zeta^\alpha,
                     \qquad\alpha=(2-\epsilon-p_+)/2>0 .            \tag{9}
$$
具体地，取 $\theta=c'\sqrt\zeta$。小位移的和用 (5) 的 $|z|^{2-\epsilon}$ 与 (1) 型逆核上盖，得到逐点费用
$$
       C Q(d/s)^\epsilon\,\theta^{2-\epsilon-p_+}/\chi_s .
$$
中段仍用 $\zeta\theta^{-p_+}$，大位移仍用球和，按第二小间距的计数求和即得 (9)。距离有界的首段亦可直接由近窗及球和上盖。

全程可取 $V_0=U$，$\zeta=\min(1,(d/\ell)^\beta)$，由 (2) 即得两项上盖，必要时把 $\beta$ 再缩小。若 $i=c$，还可取 $\zeta=\min(1,(d/R)^\beta)$，因为在 $c$ 周围半径 $R/16$ 内有 $Cq(R)^2$ 上盖。另一选择为 $V_0=V_\infty$，$\zeta=\min(1,(\ell/d)^\beta)$，由 (4) 和滑动增长得到两项上盖。确实，按距最近标的二幂分解，较小半径的费用由 $p_->\beta$ 求和。$D*V_\infty$ 与 $\rho$ 只在 $a,b$ 处不同，故后一选择只用于 $d>1$。

于是任一最近标下，壳费用至多为 $Cq(R)\min\{(d/\ell)^{\alpha\beta},(\ell/d)^{\alpha\beta}\}$。这证明总变差和小球上盖。最近标为 $a,b$ 时，对 $|x-a|>u\ge2\ell$ 求和只需 $d\gtrsim u$。最近标为 $c$ 时，壳费用还有 $(d/R)^{\alpha\beta}$ 的上盖。先对 $d\le\sqrt{\ell R}$ 用这一项，其余用 $(\ell/d)^{\alpha\beta}$，总费用至多 $Cq(R)(\ell/R)^{\alpha\beta/2}$。这支付 $u\le2R$ 的尾项。更大的 $u$ 再限制 $d\gtrsim u$。调整 $\nu$ 后得到 (1)。

[pointwise]: ../paper/pointwise.tex
[odd]: ../higher/odd-projection.md
[gradient]: shift.md#层间损失只需在中间大小的窗中测量
