# 切楔图上的半轴平移与两个截锥的交

固定原题的一枚实际磁切线 $X$，二点 $K(1)=1$。使用增广网，保留 06 [双截锥交 (1)][intersection]、[条带交 (1)–(4)][hardy]、02 [单侧抛物线荷][cap]、[两侧投影 (3)–(5)][tangent]、07 [正能量扇区][energy]的候选前提。主要用途见[盘心读数](center.md)。本文在每份图权上只用一根半轴。没有把相交与极限交换。

## 一个半轴

用 $u=t-x,v=t+x$，$W=\{u<0<v\}$，$B=-\log\Delta_W/(2\pi)$，$U_s=e^{isB}$。曲率 $c>0$ 的两截锥与圆盘为
$$
 \begin{aligned}
 C_+&=\{-1/c<u<0,\ (1+cu)v>cy^2\},\\
 C_-&=\{0<v<1/c,\ -(1-cv)u>cy^2\},\\
 D&=C_+\cap C_-=
    \big\{|t|+\sqrt{(x-1/(2c))^2+y^2}<1/(2c)\big\}.
 \end{aligned}
$$
$D$ 的实空间取 06 的外正则版。取翻号奇部分以排除真空。时间反射 $\mathsf T$ 是反酉对合，保持切楔，交换两截锥，$\mathsf T B\mathsf T=B$。以 $Q=Q_+$ 记 $C_+$ 的荷，故 $K(C_+)=e^{icQ}K(W)$、$U_s Q U_{-s}=e^s Q$，$K$ 用于区域时表示真空标准实空间。

在 $b>0$ 取 $Q=b L,\ L=Y^2+\Lambda^2$，$Y=i\partial_k$。这里 $b$ 是 $v$ 平移频率，外测度含 $db/b$。$L>0$ 无零谱投影，因 $Y$ 已无原子。沿 $L$ 的谱作 $p=bL$ 的酉换元，在
$$
         L^2(\mathbb R_+,dp/p;\mathcal N),\qquad
             Q=p,\qquad B=-i\partial_{\log p}
$$
中工作。$\mathcal N$ 包含横坐标及全部内部重数。质量、长度不要求对易。对 $p$ 用酉 Mellin 变换
$\widehat v(t)=(2\pi)^{-1/2}\int p^{-it}v(p)\,dp/p$。在该谱上记 $\mathsf T$ 的反酉纤维为 $\mathsf T(t)$。由于 $\mathsf T B\mathsf T=B$，这一步不反转 $t$，可先复合任一固定的纤维共轭再用线性直积分。

对每个实 $\omega$ 固定 $\lambda=e^{2\pi\omega}$。以 Tomita 图
$$
 \mathcal G_\lambda(A)=
    \{(v,\sqrt\lambda\,\overline{S_Av}): v\in\operatorname{Dom}S_A\}
                         \ \subset\mathcal H\oplus\overline{\mathcal H}
$$
的第一槽作坐标，$\Pi_A$ 表该图的正交投影。楔图的范数平方为 $\int (1+e^{-2\pi(t-\omega)})\|\widehat v(t)\|^2dt$。作半轴酉
$$
 \begin{aligned}
 g_v(p)&=p^{-1/2-i\omega}v(p),\qquad
 g_v(-p)=-i e^{\pi\omega}p^{-1/2-i\omega}(e^{-\pi B}v)(p)
                                      &&(p>0),\\
 (\mathcal W_\omega v)(r)
     &=(2\pi)^{-1/2}\int_{\mathbb R}e^{-ipr}g_v(p)\,dp
                                      &&(r>0).
 \end{aligned}                                                       \tag{1}
$$
其像是全 $L^2(\mathbb R_+,dr;\mathcal N)$。令 $E_c$ 为截在 $0<r<c$ 的投影，$\mathcal T_\omega=\mathcal W_\omega\mathsf T\mathcal W_\omega^{-1}$。楔图下有
$$
 \boxed{\begin{aligned}
   \mathcal G_\lambda(C_+)&\longleftrightarrow \ker E_c,\\
   \mathcal G_\lambda(C_-)&\longleftrightarrow\ker(E_c\mathcal T_\omega),\\
   \mathcal G_\lambda(D)&\longleftrightarrow
               \ker E_c\ \cap\ \ker(E_c\mathcal T_\omega).
 \end{aligned}}                                                     \tag{2}
$$
最后一式使用双截锥的实空间交。因两个 Tomita 算子都是 $S_W$ 的限制，公共域中实、虚两部的分解相同，所以域也取交。

## Mellin 计算

在半轴输出用
$\widetilde h(\tau)=(2\pi)^{-1/2}\int_0^\infty r^{-1/2-i\tau}h(r)\,dr$。令
$$
      a(z)=\frac{e^{-i\pi/4}}{\sqrt{2\pi}}\,
        \Gamma(1/2+iz)e^{\pi z/2}(1+e^{-2\pi z})
                       \qquad(z\in\mathbb R).
$$
则
$$
 \boxed{\begin{aligned}
   \widetilde{\mathcal W_\omega v}(\tau)
       &=a(-\tau)\widehat v(\omega-\tau),\\
   \widetilde{\mathcal T_\omega h}(\tau)
       &=-i\frac{\Gamma(1/2-i\tau)}{\Gamma(1/2+i\tau)}
                  \mathsf T(\omega-\tau)\widetilde h(\tau).
 \end{aligned}}                                                     \tag{3}
$$
具体把 $v=p^{it}$ 代入 (1)，$z=t-\omega$，两个半轴的幂函数系数依次为 $1,-i e^{-\pi z}$。在 $r<0$ 正好抵消，在 $r>0$ 由 Gamma 积分给 $a(z)r^{-1/2-iz}$。可先对光滑紧频谱的 $\widehat v$ 积分，配离开原点的 Schwartz 测试并作 Abel 正则化，即得分布等式。两半轴的 $g_v$ 平方可积，所以无原点项。$|a(z)|^2=1+e^{-2\pi z}$，由此延拓且满射。反酉性把相位换成 $a(-\tau)/\overline{a(-\tau)}$，即得第二式。

两槽同时施加 $e^{icQ}$ 与其共轭，上半轴乘 $e^{icp}$，下半轴也按带号变量乘 $e^{icp}$。后者可由 $S_W e^{icQ}v=e^{icQ}S_W v$ 及 $J_W Q J_W=Q$ 直接得到，前提是 $c\ge0$。所以 (1) 把此等距映为半轴右移 $c$，在 $0<r<c$ 补零。这证明 (2) 首式。时间反射作用在图的第一槽正是 $\mathsf T$，故给第二式。

于是压缩
$$
            H_{\omega,c}=E_c\mathcal T_\omega E_c
     \quad\text{于 }L^2((0,c),dr;\mathcal N)                         \tag{4}
$$
为实 Hilbert 空间上的自伴收缩，也是反线性算子。以 $\log r$ 作坐标并乘 $r^{1/2}$，它是截断的 Hankel 算子。确实 (3) 第二行的反线性使核依赖两坐标之和。无需假定该核为普通函数，更没有假定谱避开 $\pm1$。

## 反射下的不动向量

对 $\mathsf T\xi=\xi$，令 $x=\mathcal W_\omega\Pi_W(\xi,0)$，$a_c=E_c x$，省略第一槽记号。由 (1) 的全轴等距嵌入，
$$
          x(r)=(2\pi)^{-1/2}\int_0^\infty
                        e^{-ipr}p^{-1/2-i\omega}\xi(p)\,dp ,
                             \quad r>0 .                            \tag{5}
$$
即只取正半轴输入的 Fourier 变换在右半轴的限制。因为对任一图向量，该正半轴项给出的内积正是与 $(\xi,0)$ 的内积。

用实部内积 $(\ ,\ )_\mathbb R$。对 $0<r<c$ 上的向量 $h$ 记
$$
 \begin{aligned}
  \mathcal I_{\omega,c}(a_c)
    &=\sup_h\{ 2(a_c,h)_\mathbb R-(h,(1+H_{\omega,c})h)_\mathbb R\}\\
    &=\|(1+H_{\omega,c})^{-1/2}a_c\|^2 .
 \end{aligned}
$$
右端依谱演算，约定 $-1$ 特征空间上分量非零时无穷，否则只积 $(-1,1]$。则
$$
   \boxed{\quad
        \|(\Pi_W-\Pi_D)(\xi,0)\|^2
                             =2\mathcal I_{\omega,c}(a_c) .
          \quad}                                                    \tag{6}
$$
证明时 $x$ 在 $\mathcal T_\omega$ 下不动，(2) 的正交补为两份缺口之和的闭包。该闭包中的不动向量由 $h+\mathcal T_\omega h$ 稠密逼近，$E_ch=h$。这只需把逼近和取反射平均。与 $x$ 的实内积为 $2(a_c,h)_\mathbb R$，范数平方为 $2(h,(1+H_{\omega,c})h)_\mathbb R$。以投影变分式即得 (6)。证明没有要求两份缺口之和已闭。

[intersection]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[hardy]: ../../20261211-c4-06-exterior-response/disk/hardy.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[tangent]: ../../20261211-ising-c4-02-entropy/isolate/tangent.md
[energy]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
