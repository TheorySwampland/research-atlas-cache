# 一项逆能量与轴向二点对数斜率的线性稳定性

固定三维最近邻临界零场自由态。记 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$，$g$ 为二点谱密度，$\lambda(k)=2\sum_{i=1}^3(1-\cos k_i)$，$d_*k=(2\pi)^{-3}d^3k$。对整数 $R\ge1$ 定义
$$
 \begin{aligned}
  E_R&=\int_{[-\pi,\pi]^3}
              \frac{e^{-4R^2\lambda(k)}}{\lambda(k)^2g(k)}\,d_*k,\\
  P_R&=R^2q(R)E_R,\qquad
  L_R=2-\frac{8R^2}{E_R}\int_{[-\pi,\pi]^3}
                    \frac{e^{-4R^2\lambda(k)}}{\lambda(k)g(k)}\,d_*k,\\
  h_R&=R\,\frac{q(R)-q(R+1)}{q(R)}.
 \end{aligned}                                                        \tag{1}
$$
$E_R$ 是格 Laplace 算子的 Green 函数先演化热时间 $2R^2$ 后的逆自旋协方差能量。可先去掉原点的一个小频球再取极限。$L_R$ 是把 $R$ 视作实数时 $\log(R^2 E_R)$ 对 $\log R$ 的导数。三者 $P_R,L_R,h_R$ 均不依赖自旋场的整体常数倍。

记 $\operatorname{osc}_\infty u=\limsup_{R\to\infty}u_R-\liminf_{R\to\infty}u_R$，$\delta=\operatorname{osc}_\infty\log P$。采用[双侧严格滑动界](upper.md)与 [Qiu 定理 A][qiu] 的二点径向性。则
$$
 \begin{aligned}
    &P_R\asymp1,\qquad
     \operatorname{osc}_\infty L\le C\delta,\qquad
     \delta\le C\operatorname{osc}_\infty h,\\
    &\operatorname{osc}_\infty h
                \le C\delta\bigl(1+\log_+(1/\delta)\bigr).
 \end{aligned}                                                        \tag{2}
$$
最后一项在 $\delta=0$ 时取零。更直接地，令 $a=\liminf L_R$，则 $1<a<2$，每一条以轴上单位距离归一的实际协方差切线 $K$ 同时满足
$$
            |\log K(r)+a\log r|
                  \le C(1+|\log r|)\delta,\qquad r>0.                 \tag{3}
$$
以上常数只取决于尺度比较中的统一常数。

因此，方差归一二点极限唯一等价于 **单一原格量 $P_R$ 有极限**。若极限为 $P$，唯一核正比于 $|x-y|^{-a}$，其中 $1<a<3/2$ 由下式唯一确定
$$
                 P=
       \frac{2^{a-2}\Gamma((2-a)/2)\Gamma(a/2)}
                  {4\pi^2\,2^{3-a}\pi^{3/2}\Gamma((3-a)/2)} .       \tag{4}
$$
此处不假设所有切线的谱之间有逐点序。证明的主要一步是对两个逆能量作差后，在**空间**中出现严格正的权。以下未证明 $P_R$ 自身收敛。

## 切线上的三个量

沿任意 $R\to\infty$ 可以抽取收敛子列，使轴向核 $q(\lfloor Rr\rfloor)/q(R)$ 与谱 $g(k/R)/(R^3q(R))$ 分别有极限 $K(r)$ 与 $s(k)$。前者在 $r>0$ 的紧集上一致，后者在各开卦限局部一致并几乎处处收敛。确实，[尺度比较][scale]给 $q(R)\asymp \chi_R/R^3$ 及凸性，[谱紧性][energy]给谱的抽取。[Qiu 定理 A][qiu] 使位置核为径向，(1.2) 及轴向凸性给出径向代表，无原点原子由小盒行和上盖得出。于是 $K(1)=1$，$s$ 为 $K(|x|)$ 的 Fourier 变换且径向。对所有所得切线以及其归一伸缩 $K_b(r)=K(br)/K(b)$，令 $T(r)=r^3K(r)$，存在固定 $3/2<p_-<p_+<2$，有
$$
 s(k)\asymp T(1/|k|),\qquad
       c(u/v)^{p_-}\le T(u)/T(v)\le C(u/v)^{p_+}\quad(u\ge v>0).
                                                                         \tag{5}
$$
这是[双侧严格界](upper.md)与 $g(k)\asymp\chi_{1\vee(1/|k|)}$ 的推论。伸缩仍是真实切线，使用原列上的 $\lfloor bR\rfloor$ 即得。

谱 $s(k)$ 和
$$
                         d(k)=1/(|k|^2s(k))
$$
都是 $|k|^2$ 的 Stieltjes 函数。前一条由[法向表示](spectrum.md)的 (3) 得出，该表示在开卦限无需 Coulomb 假设，径向后只须沿一般横频趋零并用紧性。后一条由[倒数表示][energy]除以自变量得出。因此 $F(r)=r K(r)$ 为正测度的 Laplace 变换。具体地，在 $s(k)=\int (|k|^2+\lambda)^{-1}\mu(d\lambda)$ 中没有常数项，由 (5) 的高频衰减保证。对核逆变换即得
$$
                   F(r)=\frac1{4\pi}\int e^{-\sqrt\lambda r}\mu(d\lambda).
$$
该等式可先用热核表示按非负测试作积分，再用连续性。特别地 $K$ 光滑且 $r|K'(r)|\le C K(r)$，用 $r\sqrt\lambda e^{-r\sqrt\lambda}\lesssim e^{-r\sqrt\lambda/2}$ 及 (5) 即可。

在对数时间 $t$ 上定义
$$
 \begin{aligned}
  E(t)&=\int_{\mathbb R^3}
              \frac{e^{-4e^{2t}|k|^2}}{|k|^4s(k)}\,d_*k,\qquad
  p(t)=\log\!\left(e^{2t}K(e^t)E(t)\right),\\
  \ell(t)&=2+\partial_t\log E(t),\qquad
  h(t)=-\partial_t\log K(e^t).
 \end{aligned}                                                       \tag{6}
$$
在上面所取子列，$\log P_R,L_R,h_R$ 分别收敛到 $p(0),\ell(0),h(0)$。前两式由换元 $k\mapsto k/R$，$\lambda(k/R)\asymp |k|^2/R^2$ 和支配收敛得出。小频径向上盖为 $C|k|^{p_--2}\,d|k|$，大频有 Gaussian 衰减。最后一式由凸函数割线夹住单步差商得到。换成 $\lfloor e^tR\rfloor$ 则极限是同一切线上的 $p(t),\ell(t),h(t)$。故 $p$ 在全部切线、全部时间上的总振荡恰为 $\delta$，其它两项同理。上、下极值均可在某条切线的 $t=0$ 取得。

由 (5) 知 $E(0)\asymp1$，因而 $P_R\asymp1$。同时
$$
                           1+c\le\ell(t)\le2-c                      \tag{7}
$$
对某个统一 $c>0$ 成立。只需验证 $t=0$。在径向坐标 $u=|k|$，$E(0)$ 正比于 $\int_0^\infty e^{-4u^2} d(u)\,du$，$2-\ell(0)$ 是 $8u^2$ 在此权下的均值。$d$ 递减且由 (5) 非常数，故该均值严格小于单用 $e^{-4u^2}$ 时的 $1$，且严格为正。极值可达即给统一空隙。

## 逆能量作差

允许 $K_i$ 为上述切线，或单位归一的纯幂 $K_i(r)=r^{-\alpha}$，其中 $\alpha$ 在 $(1,2)$ 的固定紧子区间内。用 $s_i,d_i,T_i,E_i$ 表示对应的量，定义
$$
        W_{12}(x)=\int_{\mathbb R^3}e^{ik\cdot x}
                           e^{-4|k|^2} d_1(k)d_2(k)\,d_*k .
$$
则 $W_{12}>0$ 且
$$
 \begin{aligned}
 E_1(0)-E_2(0)
     &=\int_{\mathbb R^3}(K_2-K_1)(|x|)\,W_{12}(x)\,d^3x,\\
 W_{12}(r)&\asymp
  \begin{cases}
          1,&0\le r\le1,\\
          r/(T_1(r)T_2(r)),&r\ge1,
  \end{cases}
      \qquad r |W_{12}'(r)|\le C W_{12}(r).                         \tag{8}
 \end{aligned}
$$
第一式的代数是 $(s_2-s_1)d_1d_2=|k|^{-4}(1/s_1-1/s_2)$。以下说明正性及每项的积分。

由于 $d_i$ 为 Stieltjes，$D(k)=d_1(k)d_2(k)$ 是 $|k|^2$ 的 Laplace 变换，写 $D(k)=\int_0^\infty e^{-v|k|^2}\,\nu(dv)$，$\nu\ge0$。因此
$$
 W_{12}(r)=\int_0^\infty [4\pi(v+4)]^{-3/2}
                      \exp[-r^2/(4(v+4))]\,\nu(dv).
$$
将每个热核分别与 $K_i$ 配对，Tonelli 给 $\int K_2 W_{12}=E_1(0)$ 及对换等式。由 (5) 和纯幂公式，$D(1/r)\asymp r^4/(T_1(r)T_2(r))$，且对 $u\ge r$ 有
$$
       c(u/r)^{b_-}\le D(1/u)/D(1/r)\le C(u/r)^{b_+}
                    \quad(0<b_-<b_+<2).
$$
于是 $\nu([0,r^2])\le eD(1/r)$，对充分小固定 $\xi>0$ 与充分大固定 $M$ 有 $\nu([\xi r^2,M r^2])\gtrsim D(1/r)$。后者在 $D(1/r)$ 的积分中将前段用 $eD(1/(\sqrt\xi r))$ 上盖，尾段用 $e^{-M/2}D(1/(\sqrt2 r))$ 上盖即可。对 $r\ge1$，中段直接给 $W_{12}\gtrsim r^{-3}D(1/r)$。上界对 $v\le r^2$ 使用核的上确界 $Cr^{-3}$，对更大的 $v$ 逐二幂求和。径向导数乘 $r$ 后可将指数因子中的 $4$ 改成 $8$ 作同样估计。对 $r\le1$ 用 $r=1$ 的中段给下界，其余仍用热核。由此得到 (8)。

## 一个严格正的平均

固定切线 $K$，置 $W=W_{11}$，在实轴上定义概率密度
$$
             w(u)=\frac{4\pi}{E(0)}\,e^{3u}K(e^u)W(e^u).
$$
归一性是 $\int K W=E(0)$。由 (8) 和对 $K'$ 的控制，
$$
 w(u)\asymp\begin{cases}
             T(e^u),&u\le0,\\
             e^u/T(e^u),&u\ge0,
            \end{cases}
 \qquad |w'(u)|\le C w(u).                                         \tag{9}
$$
取 $K_1=K_{e^t}$ 与 $K_2=K$，对 (8) 的第一式在 $t=0$ 求导，得
$$
                 p'(0)=\int (h(u)-h(0))w(u)\,du,\qquad
                 \ell(0)=\int h(u)w(u)\,du .                       \tag{10}
$$
确实 $E_1(0)=e^{2t} K(e^t) E(t)$，而 $K_{e^t}(e^u)$ 的导数为 $K(e^u)(h(0)-h(u))$。差商极限中 $W_{12}\to W$ 由热截断的谱支配收敛给出，绝对上盖由 (5)、(8)、(9) 可积。

因 $h=\ell-p'$，分部积分并扣去 $p(0)$ 给
$$
                 \left|\int(\ell(u)-\ell(0))w(u)\,du\right|
                        \le C\delta .                              \tag{11}
$$
取一条 $\ell(0)$ 达到全部切线的上极值或下极值的切线，记 $\alpha=\ell(0)$。在该切线上，(11) 的绝对值可以放进积分。于是
$$
     \int_{-\infty}^0|\ell(u)-\alpha|T(e^u)\,du
      +\int_0^\infty|\ell(u)-\alpha|\frac{e^u}{T(e^u)}\,du
                          \le C\delta .                            \tag{12}
$$
特别地若 $\delta=0$，严格正性立刻给这两条极端切线均为纯幂。

## 用同一笔误差比较纯幂

设 $T_\alpha(r)=r^{3-\alpha}$，并令 $\overline T(t)=T(e^t)\exp(p(t)-p(0))$。则 $\partial_t\log\overline T=3-\ell(t)$。在 $t<0$ 用初值 $\overline T(0)=1$ 向后积分，得到
$$
 |\overline T(t)-T_\alpha(e^t)|
  \le\int_t^0 e^{(3-\alpha)(t-u)}|\ell(u)-\alpha|\overline T(u)\,du .
$$
在 $t>0$ 对 $e^t/\overline T(t)$ 向前积分，得到
$$
 \left|\frac{e^t}{\overline T(t)}-\frac{e^t}{T_\alpha(e^t)}\right|
  \le\int_0^t e^{(\alpha-2)(t-u)}
                  |\ell(u)-\alpha|\frac{e^u}{\overline T(u)}\,du .
$$
由 (7) 两个指数核可积。把左边的 $\overline T(t)$ 换回 $T(e^t)$，误差积分为 $O(\delta)$，因为 $p$ 一致有界且 (9) 可积。因此 (8) 对 $K$ 与纯幂 $K_\alpha$ 的差给
$$
 \begin{aligned}
 |E(0)-E_\alpha(0)|
 &\le C\int_{-\infty}^0 |T(e^t)-T_\alpha(e^t)|\,dt\\
 &\quad+C\int_0^\infty e^t
          |1/T(e^t)-1/T_\alpha(e^t)|\,dt
 \le C'\delta .                                                    \tag{13}
 \end{aligned}
$$

纯幂 $r^{-\alpha}$ 的 Fourier 变换为 $c_\alpha |k|^{\alpha-3}$，$c_\alpha=2^{3-\alpha}\pi^{3/2}\Gamma((3-\alpha)/2)/\Gamma(\alpha/2)$，可将 $r^{-\alpha}$ 写成 Gaussian 的 Gamma 积分算得。径向积分即给 $E_\alpha(0)$ 为 (4) 右侧。记 $\Psi=\Gamma'/\Gamma$。对 $1\le\alpha<2$ 有
$$
 \frac{d}{d\alpha}\log E_\alpha(0)
  =\log 4+\tfrac12\left[
    \Psi((3-\alpha)/2)+\Psi(\alpha/2)-\Psi((2-\alpha)/2)
   \right]\ge\log 2-\tfrac12>0 .
$$
这里用 $\Psi$ 递增及 $\Psi(1/2)=-2\log2-\gamma_{\rm E}$，$\gamma_{\rm E}<1$。把 (13) 用于两条极端切线，原 $E(0)$ 的对数差至多 $\delta$，故两极端 $\alpha$ 的差至多 $C\delta$。这证明 (2) 中 $\operatorname{osc}_\infty L$ 的估计。对任意切线积分 $\partial_t \log K(e^t)=p'(t)-\ell(t)$ 即得 (3)。

## 斜率的振荡

由 (10)，$\ell(t)$ 一直介于 $h$ 的两个极值之间。用 $\partial_t\log T(e^t)=3-h(t)$ 代替上一节的 $\overline T$ 方程，比较任意两条切线。在负半轴以第二条切线的 $T$ 作齐次解，在正半轴用其 $e^t/T$ 作齐次解，指数核上盖分别为 $Ce^{p_-(t-u)}$ 与 $Ce^{(1-p_-)(t-u)}$，由 (5) 可积。于是 (13) 的右端换为 $C\operatorname{osc}_\infty h$，即得 $\delta\le C\operatorname{osc}_\infty h$。

最后 $p$ 在统一的水平窄带内有一致有界的全纯延拓。对 $K(e^{t+iv})$ 使用 $F$ 的 Laplace 表示，$|v|$ 足够小时，与实轴值的差至多 $C|v|K(e^t/2)\lesssim |v|K(e^t)$。对 $E(t+iv)$ 用 (6) 的 Gaussian 积分亦得差至多 $C|v|E(t)$，比较实时间 $t-\log2$ 并用 (5) 即可。因此可选对数支且 $p$ 的延拓有界。若 $0<\delta<1$，在实轴和固定高度 $\pm b$ 之间对 $p-p(0)$ 用三线定理，得上盖 $C\delta^{1-|\Im t|/b}$。用半径 $b/[2(1+\log(1/\delta))]$ 的小圆作 Cauchy 估计，得到 $|p'|\lesssim\delta(1+\log(1/\delta))$。$\delta=0$ 或 $\delta\ge1$ 直接处理。结合 $h=\ell-p'$ 完成 (2)。

若方差归一二点唯一，轴向归一后也唯一，因为任意切线的 $K(1)>0$。其归一伸缩不变，故 $K$ 为纯幂且 (5) 强制 $1<a<3/2$，从而 $P_R$ 收敛。反向由 (3) 已知。轴向规范与题面正参考窗方差规范间的变换由 (5) 的一致可积性保证，实半径用相邻整数夹逼即可。

[qiu]: https://arxiv.org/pdf/2611.35889#page=3
[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
