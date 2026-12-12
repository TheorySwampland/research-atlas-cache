# 从一次越界前的剩余距离选择协方差指数

取[原格 Green 表示](walk.md)中任一固定 $t\ge t_0$，步长分布为 $p_t$。只读这支游走的第一坐标 $S_m$，$S_0=0$。对整数 $n\ge1$ 令
$$
 T_n=\inf\{m:S_m>n\},\qquad M_n=\max_{0\le m<T_n}S_m,\qquad
                      A_n=\frac{n-M_n}{n}.
$$
$A_n\in[0,1]$ 是越过目标前仍未走完的比例。写 $g$ 为原格自旋谱的穿孔环面连续代表。以下等价。

* 方差归一的原格二点函数有唯一切线。
* $E A_n$ 在 $n\to\infty$ 时有极限。
* 下列单个轴向 Fourier 系数在乘以 $n$ 后有极限
$$
           c_n=\int_{-\pi}^{\pi}
                \cos(n\theta)\log\bigl(g(\theta,0,0)+t\bigr)
                                  \frac{d\theta}{2\pi}.              \tag{1}
$$

上述条件成立时，二点核正比于 $|x-y|^{-2\Delta}$，且
$$
       \boxed{\qquad
         \Delta=\frac12+\lim_{n\to\infty} E A_n
                    =\frac32-\lim_{n\to\infty}n c_n .
             \qquad}                                                 \tag{2}
$$
由[严格滑动界](upper.md)有 $0<\lim E A_n<1/4$。这里给出判据与指数公式，尚未证明所示剩余比例收敛。二点判据中的径向性沿用 [Qiu 定理 A][qiu]。

## 一个精确的均值

记 $\varphi(\theta)=E e^{i\theta S_1}$，$\tau=\inf\{m>0:S_m>0\}$，$H=S_\tau$，$f(z)=E z^H$。严格上升和下降的阶梯时刻都几乎必然有限。事实上非退化对称独立增量的部分和不可能几乎必然有界，任意固定长度的一串正步都会出现。上无界和下无界各为尾事件，由对称性和零一律均有概率一。故 $T_n$ 有限，依次严格刷新最大值的高度是独立同律正整数 $H_1,H_2,\ldots$ 的部分和。于是
$$
 M_n=\sum_{k\ge1}H_k\,\mathbf1_{\{H_1+\cdots+H_k\le n\}},\qquad
 \sum_{n\ge0} E M_n\,z^n=\frac{z f'(z)}{(1-z)(1-f(z))}
                             \quad(0<z<1).                          \tag{3}
$$
取 $M_0=0$。

下面直接证明所需的一维分解。设 $0<q<1$，$f_q(w)=E[q^\tau w^H]$，$g_q(w)$ 为首次弱下降时刻与下降高度的相应生成函数，$b_q=g_q(0)$。对任意有限路径，按最大值首次出现的位置切开。前段终点是严格上升记录，后段相对起点一直非正。将后段的步长次序反转，终点即为弱下降记录。两个记录部分都包括空路径，按相邻记录分段的独立性给
$$
 \frac1{1-q\varphi(\theta)}
       =\frac1{1-f_q(e^{i\theta})}
                  \frac1{1-g_q(e^{-i\theta})}.
$$
严格下降之前允许任意多个高度为零的弱下降，故由对称性 $g_q(w)=b_q+(1-b_q)f_q(w)$。令 $q\uparrow1$ 得
$$
         1-\varphi(\theta)=(1-b)|1-f(e^{i\theta})|^2,
         \qquad b=\lim b_q<1,                                      \tag{4}
$$
其中 $b<1$ 因第一步有正概率严格下降。由[Green 表示](walk.md)，$1-\varphi(\theta)=1/[D_t(0)(g(\theta,0,0)+t)]$。

在单位圆盘内写 $-\log(1-f(z))=\sum_{k\ge1} d_k z^k$。因 $P(H=1)>0$，在 $0\le r<1$ 有
$$
  2\ge|1-f(re^{i\theta})|
       \ge P(H=1)(1-r\cos\theta)\ge c\theta^2\qquad(|\theta|\le\pi).
$$
故边界对数的实部可在 $L^1$ 中取极限。用 (4) 可知 $d_n=c_n$。类似地对 $-\log(1-q\varphi)$ 展开，令 $q\uparrow1$，$P(S_1=1)>0$ 提供同样的可积支配。由 (3)，得到
$$
 \boxed{\quad
     c_n=\sum_{m\ge1}\frac{\Pr(S_m=n)}m,\qquad
     E A_n=\frac1n\sum_{j=1}^n (1-j c_j).
      \quad}                                                        \tag{5}
$$

## 两列互补的递减系数

令 $\omega(\theta)=2(1-\cos\theta)$。[轴向转移表示][scale]使 $g(\theta,0,0)+t=B(\omega(\theta))$，其中 $B$ 为正 Stieltjes 函数。轴上临界代表与次临界极限相同，见[全环面估计](walk.md#全环面的乘子估计)。$1/(zB(z))$ 亦为 Stieltjes，由[倒数表示][energy]除以 $z$ 即得。两者在零频的对数都绝对可积。

对上述任一个 Stieltjes 函数 $B$，$\log B(\omega(\theta))$ 的正序号 Fourier 系数非负且随序号递减。用
$$
         \log B(z)=\int_0^\infty
                  \left(\frac1{1+u}-\frac1{B(z)+u}\right)du .
$$
逐 $\theta$ 对 $u$ 的绝对积分恰为 $|\log B|$。固定 $u$，对 $1/(B+u)$ 用倒数表示。负的一次项 $-b\omega$ 只在正序号 $1$ 给正贡献，积分中的 $-\omega/(\omega+\xi)$ 在正序号有与 $\xi/(\omega+\xi)$ 相同的系数。这些系数为正常数乘 $\rho_\xi^n$，其中 $0<\rho_\xi<1$ 由 $\rho_\xi+\rho_\xi^{-1}=2+\xi$ 确定，直接展开几何级数即可。对 $\xi$ 可先紧截断再用 $\int (1+\xi)^{-1}\nu(d\xi)<\infty$ 取极限。

现在两列系数的和来自 $-\log\omega=-2\log|1-e^{i\theta}|$，即 $1/n$。因此
$$
          c_n\ge0,\qquad 1/n-c_n\ge0,\qquad
          c_n,\ 1/n-c_n\text{ 均非增}.                             \tag{6}
$$
置 $a_n=1-nc_n$，则 $0\le a_n\le1$ 且 $|a_{n+1}-a_n|\le1/n$。若 $E A_n$ 有极限，(5) 给任意固定 $\epsilon>0$ 下，$n$ 至 $\lfloor(1+\epsilon)n\rfloor$ 的局部均值也趋于同一极限。这段内每项与 $a_n$ 的差至多 $\epsilon$，再取 $\epsilon\downarrow0$ 即得 $a_n$ 收敛。此即第二与第三项等价。

## 不假设收敛时的对数平均

仍用 $a_n=1-nc_n$。有
$$
  \log\chi_R=2\sum_{j=1}^R c_j+O(1),\qquad
  -\frac{\log q(R)}{2\log R}
    =\frac12+\frac1{\log R}\sum_{j=1}^R\frac{a_j}j
                                      +O(1/\log R) \quad(R\ge2).
$$
确实在 $\theta=1/R$ 用 $\log(g(\theta,0,0)+t)$ 的 Fourier 级数。由于 (6)，低于等于 $R$ 的项将 $\cos(j/R)$ 换为一，误差至多 $C\sum_{j\le R}j/R^2$。高于 $R$ 的尾部由单调性和几何级数界至多为 $C R c_{R+1}\le C$。这里级数在任一离开零的紧区间一致收敛，极限由系数唯一性与连续性确定。再用 $g(1/R,0,0)\asymp\chi_R\asymp R^3q(R)$ 即得。故只要求轴向对数指数存在，等价于要求 $a_j$ 的对数平均存在。[有限横截面上的谱移](shift.md)允许把 $j c_j$ 换为一次秩一压缩前后的热迹差，误差在上述对数平均后为 $o(1)$。

## 从这一项得到整条谱

写 $L(s)=\log(1-f(e^{-s}))$，$s>0$。由 (1)、(4)，
$$
 \begin{aligned}
  L'(s)&=\sum_{n\ge1} n c_n e^{-ns},\\
  L(s)&=\frac12\int_{-\pi}^\pi
          \frac{\sinh s}{\cosh s-\cos\theta}
                          \log(1-\varphi(\theta))\,\frac{d\theta}{2\pi}
                  -\tfrac12\log(1-b).
 \end{aligned}                                                       \tag{7}
$$
第二式是 Poisson 积分，亦可直接按 Fourier 系数计算。若 $n c_n\to\alpha$，则 $sL'(s)\to\alpha$，故对任意 $u>0$ 有
$$
                     L(us)-L(s)\longrightarrow \alpha\log u.       \tag{8}
$$

沿任一实际谱切线 $g(k/R)/\chi_R\to S(k)$，穿孔空间局部一致性见[全环面估计](walk.md#全环面的乘子估计)。它是径向正函数。令
$$
              H_*(v)=\log\frac{S(e_1)}{S(v e_1)}\qquad(v\ne0).
$$
在 (7) 两个 Poisson 核的差中减去频率常数 $\log(1-\varphi(1/R))$，并令 $\theta=v/R$。由[滑动比较](upper.md)，对 $|v|\le\pi R$ 对数差的绝对值至多 $C(1+|\log |v||)$，而换元后核由 $C_u/(1+v^2)$ 上盖。由此
$$
 \lim_R [L(u/R)-L(1/R)]
   =\frac12 \int_{\mathbb R}
        \left(\frac{u}{\pi(u^2+v^2)}-\frac1{\pi(1+v^2)}\right)
                                                  H_*(v)\,dv.       \tag{9}
$$
$2\alpha\log|v|$ 代入右边恰给 $\alpha\log u$。因此 (8) 表明 $H_*(v)-2\alpha\log|v|$ 在所有尺度的 Cauchy 密度下均值相同。再减去该共同常数，所得偶函数 $B_*(v)$ 满足
$$
                \int_0^\infty \frac{B_*(v)}{u^2+v^2}\,dv=0
                       \qquad (u>0).
$$
在 $u^2=1$ 逐阶微分，得有限带符号测度 $B_*(v)\,dv/(1+v^2)$ 经 $v\mapsto1/(1+v^2)$ 推前后的各阶矩为零。多项式稠密，故 $B_*=0$，再由连续性及 $H_*(1)=0$ 知共同常数为零。由径向性，$S(k)=S(e_1)|k|^{-2\alpha}$。严格滑动界给 $3/2<2\alpha<2$，逆变换和方差规范遂确定唯一二点核，且 $\Delta=(3-2\alpha)/2$。

## 逆向

若方差归一的二点唯一，由伸缩即为幂核，设谱指数为 $2\alpha$，见[逆能量判据](inverse.md)。于是 (9) 给 (8)，对全体 $s\downarrow0$ 成立，可沿 $R=\lfloor1/s\rfloor$ 作同一换元，因 $Rs\to1$。由 (7) 的首式 $L'$ 递减，以 $u<1$ 与 $u>1$ 的割线夹逼再令 $u\to1$，得 $sL'(s)\to\alpha$。

最后，$0\le n c_n\le1$，正测度 $s\sum_{n\ge1} n c_n\delta_{sn}$ 的 Laplace 变换在任意 $v>0$ 趋于 $\alpha/v$。这些测度在有界区间上一致有界，尾部的指数积分亦一致收敛，故局部弱极限为 $\alpha\,dx$。唯一性可将测度乘 $e^{-x}$ 后推前到 $[0,1]$ 上的 $e^{-x}$ 坐标，用各整数次矩确定。取 $s=1/N$ 及区间 $[0,1]$，便得 $N^{-1}\sum_{n\le N} n c_n\to\alpha$。由 (5) 及 (6) 后的论证，$n c_n\to\alpha$。这证明所述等价及 (2)。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
[qiu]: https://arxiv.org/pdf/2611.35889#page=3
