# 保楔路径的有限强度估计与三分之一次门槛

接[谱概率稿](kkfamily.md)、[两参数热轨道](kkheat.md)。加用 02 [额外四分之一阶 (1)–(3)][quarter] 的实际测试及候选前提。不假设角平均能代替固定角。

## 1　无条件幂界

采用 $K_n,V_n(t)$ 的同一套物理模数据。对一份稠密线性族的 $x$，每个 $\gamma>1/3$、$n\ge1,\ 0\le t\le1$，
$$
 \begin{aligned}
   \|(V_n(t)-1)x\|^2&\le C_{x,\gamma}\,t n^\gamma,\\
   \|\mathbf1_{|K_n|>L}x\|^2&\le C'_{x,\gamma}\,n^\gamma/L
                                                 \quad(L\ge 1).
 \end{aligned}                                                     \tag{1}
$$
因此对每个 $\epsilon>0$，在**所有**向量上 $|K_n|>n^{1/3+\epsilon}$ 的谱尾趋零，且 $V_n(t_n)$ 在 $|t_n|\le n^{-1/3-\epsilon}$ 上一致强趋于恒等。特别这里控制的是每个 $n$，不只是一份对数平均。若要把这结论用于[谱紧性](kkfamily.md)尚需在 $L$ 固定而 $n\to\infty$ 时有趋于零的尾上盖。

## 2　用热能支付负阶的测试

这一节暂令 $\mathsf H=2a$，$\mathsf Q=Q=b(Y^2+h)$，$\mathsf C=i[\mathsf H,\mathsf Q]$。两参数稿的 (1)、(3)、(5) 在 $\mathsf H,\mathsf Q$ 上原样成立，那里 $M$ 换成 $\sqrt{\mathsf H}$。确实 02 [热核 (2)][heat] 给同一收缩，长度截断用 $\sqrt{\mathsf Q}$，两个 $b$ 因子在热尾中相消。相位共轭的二次系数为 $4\mathsf Q$，在 $b$ 正紧段的逐纤维计算即为内部式加横向普通平方。真空上全为零。

令 $u$ 为 02 四分之一阶稿中的高斯 boost 测试，$1/4<p<1/2$。有
$$
      |\mathsf C(v,u)|\le C_{u,p}\|(1+\mathsf H)^p v\|,
       \qquad u\in{\rm Dom}\,\mathsf H\cap{\rm Dom}\,\mathsf Q^2 .
$$
取两参数稿正号路径 $v_n(r)$，初值 $u$。记
$D=\|u\|^2-\|v_n(t)\|^2$。把方程与固定的 $u$ 测试并取实部得
$$
 \begin{aligned}
  D+\|v_n(t)-u\|^2
   &\le C\left[\frac tn+t+
             t^{1-p}\left(\int_0^t\|\sqrt{\mathsf H}v_n(r)\|^2dr\right)^p
              \right]\\
   &\le C'\big[t+t^{1-p}(n D)^p\big] .                              \tag{2}
 \end{aligned}
$$
第一项用 $\mathsf H u$ 的普通范数。第二项用负阶对偶、幂插值和时间 Hölder。可先在初值槽取紧长度近似，固定测试槽保留 $u$。在闭内时间段上输出有带长度幂的图控制，故交换子两项与 02 的弱式相同，具体将 $\mathsf H^{1-p}\mathsf Q u$ 与 $\mathsf H^p v_n$ 配对，另一项用 $\mathsf Q\mathsf H u$。再用两参数稿 (3) 在积分图范数中回到原初值，且可送下端至零。由 Young 不等式将后一项吸收一半 $D$，得
$$
        D+\|v_n(t)-u\|^2\le C_{u,p}\,t n^{p/(1-p)} .                \tag{3}
$$

## 3　从中线返回每一个实际强度

对固定 $n,t$，函数
$$
    z\mapsto \|u\|^2-\Re\langle u,V_{ne^z}(t)u\rangle
$$
在 $0<\Im z<\pi$ 为有界非负调和函数，见两参数稿 (2) 的证明。中点 $z=i\pi/2$ 的算子是
$$
 e^{n\mathsf Q}\exp[-(1-e^{-t})\mathsf H/(4n)]e^{-ne^t\mathsf Q}.
$$
作用在 $u$ 上恰为 $v_{ne^t}(t)$。用 (3)，再由条带中点 Poisson 公式仅保留实边非负项，得
$$
       \int_{\mathbb R}\|(V_{ne^r}(t)-1)u\|^2\,\frac{dr}{\cosh r}
                           \ \le\ C_{u,p}\,t n^{p/(1-p)}.          \tag{4}
$$

再作一次普通的 boost 磨光，
$x=\int\chi(s)e^{isB}u\,ds$，$\chi$ 为光滑紧支实函数。由
$V_n(t)e^{isB}=e^{isB}V_{ne^{-s}}(t)$，Cauchy–Schwarz 与 (4) 得 (1) 首行，取 $p$ 充分近 $1/4$。这样的 $x$ 全系，且在 $B$ 域中。故
$\|(e^{itK_n}-1)x\|^2\le C t n^\gamma$。在 $0<t<1/L$ 平均，$|\omega|>L$ 时 $|e^{it\omega}-1|^2$ 的平均有正常数下界，得 (1) 次行。负时间用 $V_n(-t)=V_{ne^{-t}}(t)^*$ 和酉性即可。

同样证明还说明，只要**个别**非真空 $u$ 能将负阶估计做到 $p=0$，且有上面用到的其余域和弱式，就可在其 boost 磨光后的非零向量上推出固定小时间的非退化。事实上 (1) 的 $n^\gamma$ 此时可换成一，再取对数平均。下一步要控制从 $p>1/4$ 到零的这段损失，或者直接对热方程的交叉配对改进 (2)，尚未完成。

[quarter]: ../../20261211-ising-c4-02-entropy/audit/quarter.md
[heat]: ../../20261211-ising-c4-02-entropy/heat.md
