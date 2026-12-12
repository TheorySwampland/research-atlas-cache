# 两枚普通角零向量检验一条磁切线

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。固定题定三维单位键最近邻、精确临界、零场、无限体积自由态的任一实际归一磁切线 $X$，采用增广网。保留[单重性](single.md)、t16y [缩盘时间轴](../../20261211-scale-rigidity/traceprobe/tiny.md)、[有限宽](../../20261211-scale-rigidity/traceprobe/width.md)、[单磁反演](../../20261211-scale-rigidity/traceprobe/inversion.md)、[推进角矩](../../20261211-scale-rigidity/traceprobe/turn.md)、[质量奇次](../../20261211-scale-rigidity/traceprobe/odd.md)、[类时相位](../../20261211-scale-rigidity/traceprobe/phase.md)和 12 [小盘图下盖](../../20261212-ising-12-scale-flow/cone/triangle.md#小盘变权图的下盖)各自的候选前提。

## 判据

$E$ 表物理能量，$\mathcal H_\sigma$ 表单磁空间，$\Pi_t$ 投到其中的时间轴磁空间 $\mathcal R=L^2(w(E)dE)$。$P_\lambda$ 投到全部方向真实光荷上端至多 $\lambda$ 的交。$\Pi_r$ 是 $\mathcal R$ 内到 $\mathcal R\cap P_{r^2}\mathcal H$ 的正交投影，按[谱带交 (2)](radial.md#纯时间子空间)由二点谱权和零阶 Hankel 变换算出。$D_s$ 为时间零的中心增广开盘，半径 $s$。用实际盘模算子，置
$$
 R_{s,\lambda}=(1+e^{-\pi\lambda/s}\Delta_{D_s})^{-1},
     \qquad b_\lambda(v)=
        \liminf_{s\downarrow0}\langle v,R_{s,\lambda}v\rangle .
$$
下列两步检验合起来，等价于 $X$ 的整场伸缩固定。两步的真实上盖均未证。第一步若不成立即停止，无须定义第二枚向量。各个门槛可单独选取下极限列。

第一枚为纯时间振幅 $u(E)=(1+E)^{-1}$。要求
$$
  \boxed{\qquad b_{r^2}(u)\le\|\Pi_r u\|^2
                               \quad(r\in\mathbb Q,\ r\ge1).\qquad} \tag{1}
$$
此步已迫使 $K(t)=t^{-2d}$，其中 $1/2<d<3/4$。

以此 $d$ 定义单磁 Kelvin 酉 $\mathsf I$，置 $a=2d$。用下文给出的同一枚普通角零函数 $Y$，取第二枚向量 $v_*=\mathsf I[(1+E)^{-1}Y]$。令
$$
 \begin{split}
  C_\lambda^\sigma&=\mathsf I\mathbf1_{E\le\lambda}\mathsf I
                           \quad\text{于单磁空间，其外取零},\\
  D_*(\lambda)&=b_\lambda(v_*)-\|C_\lambda^\sigma v_*\|^2,\qquad
  \|C_\lambda^\sigma v_*\|^2
      =\frac{\|Y\|^2}{\Gamma(a)}
                  \int_0^\lambda\frac{E^{a-1}}{(1+E)^2}\,dE .
 \end{split}
$$
只要求沿一列任意稀的 $\lambda_i\to\infty$ 以快于任意逆幂的速度取等，
$$
        \boxed{\qquad
            D_*(\lambda_i)=O_N(\lambda_i^{-N})
                       \quad\text{每个固定 }N>0 .
             \qquad}                                                \tag{2}
$$
已有 $D_*(\lambda)\ge0$。特别沿任一无界列精确相等就足够。

本页的量词只用同一枚 $X$。与 t16y [一枚缩盘](../../20261211-scale-rigidity/traceprobe/test.md)的点波检验相比，改用变动门槛，全部测试向量均为普通角零，第二步不必在同一门槛检验稠密向量族。结论不自动比较不同切线。

## 第一枚与有限宽

对任意固定门槛的弱聚点 $R_\lambda$ 有
$$
  P_L\le R_\lambda\quad(2L<\lambda),\qquad
  \Pi_{\sqrt\lambda}\le R_\lambda\le P_\lambda .                     \tag{3}
$$
各投影在相应空间外均取零。第一项由 12 小盘图 (4) 对两相反荷分别取预算 $L$，再用[开盘夹逼](../../20261212-ising-12-scale-flow/cone/twovariable.md#频率与稠密性)。第二项的上侧为 t16y [共同谱带 (3)](../../20261211-scale-rigidity/traceprobe/band.md#变动图权)。下侧为 t16y [缩盘时间轴 (6)](../../20261211-scale-rigidity/traceprobe/tiny.md)，其中的 $E_\lambda^S$ 恰为 $\Pi_{\sqrt\lambda}$。确实由[谱带交 (2)](radial.md#纯时间子空间)，将 Hankel 带略缩再用二维径向光滑窗卷积，就得到该稿定义中的闭张成。

取实现 (1) 的弱聚点，正差 $R_{r^2}-\Pi_r$ 消去 $u$，故 $R_{r^2}(1-\Pi_r)u=0$。由 (3)，对 $2L<r^2$ 必有 $P_L(1-\Pi_r)u=0$，这句话已与弱聚点无关。由[单重稿 (1)](single.md#正核的结论)，$u$ 对谱族 $\Pi_r$ 循环，故对固定 $L\ge1$，
$$
        (1-\Pi_{\sqrt{2L}})\Pi_t P_L=0 .
$$
事实上有理 $r>\sqrt{2L}$ 的各尾向量在该尾空间稠密张成，由标量谱表示的阶梯函数逼近即得。此结论在一枚 $L$ 上便由 t16y [有限宽 (1)–(5)](../../20261211-scale-rigidity/traceprobe/width.md)强制二点幂。后面仍用它在每枚 $L\ge1$ 的版本。

## 第二枚的选择

二点幂下单磁测度是
$$
   \frac{E^{a-1}\,dE}{\Gamma(a)}\, d\nu(\omega),\qquad
   \omega=\mathbf p/E,\quad
   \mu=M/E=\sqrt{1-|\omega|^2},\qquad
   d\nu=\frac{a-1}{2\pi}(1-|\omega|^2)^{(a-3)/2}d^2\omega .
$$
普通角零的变量取 $x=\mu^2$，概率密度为 $b x^{b-1}$ 于 $0<x<1$，$b=(a-1)/2$。令 $Y_l$ 为下面多项式除以自身的二次范数，$l=1,2,\ldots$，
$$
        x^{1-b}\frac{d^l}{dx^l}\left[x^{l+b-1}(1-x)^l\right].
$$
它和次数低于 $l$ 的各 $x$ 多项式正交，所以在速度盘上属于 t16y [角矩稿](../../20261211-scale-rigidity/traceprobe/turn.md#相邻角阶的两个酉)的第 $2l$ 层。任一低于 $2l$ 次的速度多项式取圆平均后是低于 $l$ 次的 $x$ 多项式。对 $j=0,\ldots,l-1$ 有
$$
       \operatorname{sgn}\langle Y_l,\mu^{2j+1}\rangle
                         =(-1)^{j+1}.                              \tag{4}
$$
确实分部 $l$ 次得到 $(-1)^l\prod_{h=0}^{l-1}(j+1/2-h)$ 乘严格正积分，零端的各边项至少按 $x^{b+j+1/2}$ 消失。取
$$
                        Y=\sum_{l\ge1} e^{-l^2}Y_l .
$$
这给出一枚只依赖二点幂的普通角零向量。定义 $v_*$ 时，能量因子在两端二次可积，用的是 $0<a<2$。

## 反演余项的检出

取任意 $L\ge1$ 和 $v\in P_L\mathcal H$。以 $\Pi_\sigma$ 表单磁投影，置
$$
              f=\Pi_\sigma v,\qquad g=\mathsf I f.
$$
由第一步在 $2L$ 的有限宽，t16y [角矩 (4)、(7)、(8)](../../20261211-scale-rigidity/traceprobe/turn.md)及[质量奇次 (1)](../../20261211-scale-rigidity/traceprobe/odd.md#奇偶分解)适用，输出宽取 $R=4L$。因此
$$
 \begin{gathered}
        f(E,\omega)=\sum_{k\ge0} E^k A_k(\omega),\qquad
        A_k=B_k(\omega)+\mu C_{k-1}(\omega),\\
        \deg B_k\le k,\qquad \deg C_{k-1}\le k-1,\qquad C_{-1}=0,\\
 \langle Y_l,g(E,\cdot)\rangle
       =\sum_{0\le k<2l} E^{-a-k}
             \frac{\Gamma(a+2l+k)}{\Gamma(2l-k)}
                              \langle Y_l,A_k\rangle \qquad(E>R).
 \end{gathered}                                                     \tag{5}
$$
写
$$
      \mathcal L_k(A)=
         \sum_{2l>k} e^{-l^2}
             \frac{\Gamma(a+2l+k)}{\Gamma(2l-k)}
                                \langle Y_l,A\rangle .
$$
在 $E>\max(1,R)$ 求和可得
$$
         \langle Y,g(E,\cdot)\rangle
                  =E^{-a}\sum_{k\ge0}E^{-k}\mathcal L_k(A_k).
                                                                    \tag{6}
$$
内级数作为 $1/E$ 的幂级数在各复紧集绝对收敛。由角矩稿 (7)，固定 $v,L$ 有 $\|A_k\|\le C_v C_L^k$。在 $0\le k<2l$，Gamma 商至多为 $\exp(C l\log(l+1))$，由 $e^{-l^2}$ 支付。于是逐项操作合法，包括下文的尾积分。

对 $\lambda>2L$ 取实现 $b_\lambda(v_*)$ 的弱聚点。t16y [单磁反演 (1)](../../20261211-scale-rigidity/traceprobe/inversion.md#定义)给 $0\le R_\lambda-C_\lambda^\sigma\le1$，而 (3) 给 $R_\lambda v=v$。故
$$
 \begin{aligned}
  \frac1{\Gamma(a)}
     \left|\int_\lambda^\infty
       \frac{E^{a-1}}{1+E}\langle Y,g(E,\cdot)\rangle\,dE\right|
   &=|\langle v_*,(R_\lambda-C_\lambda^\sigma)v\rangle|\\
   &\le D_*(\lambda)^{1/2}\,\|v\| .
 \end{aligned}                                                      \tag{7}
$$
若 (6) 第一枚非零系数在 $k$，左侧必等于
$$
       \frac{|\mathcal L_k(A_k)|}{(k+1)\Gamma(a)}
                     \lambda^{-k-1}+O_v(\lambda^{-k-2}),
$$
与 (2) 矛盾。因此对每个 $k$ 和每个有限共同谱带向量都成立
$$
                   \mathcal L_k(\mu C_{k-1})=0 .                   \tag{8}
$$
$B_k$ 在此式没有贡献，因为 $2l>k$。这也说明检验的失败机制。若对某个 $v$ 检出首项 $k$，则所有充分大的 $\lambda$ 都有 $D_*(\lambda)\ge c_v\lambda^{-2k-2}$。

## 最大推进项的符号

将 $C_{k-1}$ 齐次化为 $C(p)=E^{k-1}C_{k-1}(\mathbf p/E)$，$p=(E,\mathbf p)$。实 Lorentz 变换把有限共同谱带向量仍送进某个有限共同谱带，由 12 [换元 (1)–(2)](../../20261212-ising-12-scale-flow/cone/triangle.md#结论)。单磁投影与这一作用对易，质量 $M$ 不变。由 (5) 每个有限推进后的齐次系数逐项变换，理由同 t16y [普通角零的推进](../../20261211-scale-rigidity/traceprobe/odd.md#只检查普通角零)。故 (8) 给出
$$
       \mathcal L_k\big(\mu C(h(1,\omega))\big)=0
              \qquad\text{每个正时实 Lorentz 变换 }h .             \tag{9}
$$

假若 $C\ne0$，提出最高次的二次型因子，
$$
     C(p)=(E^2-|\mathbf p|^2)^j B(p),\qquad q=\deg B=k-1-2j.
$$
存在单位向量 $n$ 使 $B(1,n)\ne0$。否则由齐次性它在未来及过去实光锥均为零。按 $E$ 除以 $E^2-|\mathbf p|^2$ 后的余式至多一次，在两实根都为零，必整除。取方向 $n$、快度 $t$ 的推进 $h_t$，号选为
$$
          e^{-t}h_t(1,\omega)\longrightarrow
                (1+n\cdot\omega)(1,n)/2 .
$$
将 (9) 除以 $e^{qt}$ 并送 $t\to\infty$，仅涉及有限次多项式的系数极限。得到
$$
             \mathcal L_k\big(\mu^{2j+1}(1+n\cdot\omega)^q\big)=0 .
$$
然而去掉 $\mu^{2j+1}$ 后的普通角平均为
$$
       \sum_{h=0}^{\lfloor q/2\rfloor}
               \binom q{2h}4^{-h}\binom{2h}h(1-x)^h .
$$
展开成 $x^i$ 后各系数为 $(-1)^i$ 乘严格正数。对 $2l>k$，有 $j+i\le j+\lfloor q/2\rfloor<l$，故按 (4)，上述乘回 $\mu^{2j+1}$ 后与 $Y_l$ 配对的每一项都有同一严格符号 $(-1)^{j+1}$。$\mathcal L_k$ 中系数全正，给出矛盾。于是各个 $C_{k-1}$ 均为零。

## 结论与逆向

由 t16y [质量奇次 (2)](../../20261211-scale-rigidity/traceprobe/odd.md#奇偶分解)，得到
$$
        \mathbf1_{E>4L}\mathsf I\Pi_\sigma P_L=0
                                                   \quad(L\ge1).
$$
t16y [类时相位 (1)–(7)](../../20261211-scale-rigidity/traceprobe/phase.md#接回完整-c)在一条轨道上的部分遂给出 $X$ 整场伸缩固定。这里只用该稿得到单切线固定为止，未动用不同切线间的消漂移。

反向另用 t16w 共形提升等 t16y [固定切线反演](../../20261211-scale-rigidity/traceprobe/inversion.md#整场伸缩固定时)所引候选前提。伸缩固定时每一枚 $R_\lambda$ 的单磁压缩等于 $C_\lambda^\sigma$，在纯时间子空间的限制是 $\Pi_{\sqrt\lambda}$，见 t16y [轴图的识别](../../20261211-scale-rigidity/traceprobe/test.md)。因此 (1) 沿全列取等，(2) 的差对所有正门槛恒零。
