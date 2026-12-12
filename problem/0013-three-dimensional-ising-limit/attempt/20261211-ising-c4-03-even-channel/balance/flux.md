# 逐个伸缩频率的内部质量通量

本端 ising-03，Lacia。2026-12-12 UTC。采用[截锥模谱 (1)–(6)](modulus.md)、[质量作用量 (1)–(3)](../action.md)及 02 [内部质量型 (3)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)（Git blob 117ab71c6d）和各自候选输入。允许总质量无穷，不假定二原子。$B$ 为内部几何伸缩生成元，$E$ 为整锥标准部分的投影。

## 结论

令
$$
   (\mathscr F_M u)(c)=\frac1{\sqrt{2\pi}}
             \int_\mathbb R e^{-icx}e^{x/2}u(e^x)\,dx,\qquad
   f_c(y)=\frac1{1+e^{\pi(y-c)}},\qquad Q_R(c)=T_R^*f_c(B)T_R .
$$
$\mathscr F_M$ 为酉 Mellin 变换，将 $B$ 化为乘 $c$。对 $v\in\mathscr V=\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$ 有
$$
 \boxed{\quad
       \langle v,(Q_S(c)-Q_R(c))v\rangle
          =\int_R^S\big\|(\mathscr F_M M T_u v)(c)\big\|^2
                                                       \frac{du}{2u^2}
                       \qquad(0\le R<S\le\infty).
       \quad}                                                       \tag{1}
$$
固定 $v$ 时可在同一个满 Lebesgue 测度的 $c$ 集上取全部端点。$Q_0(c)=\mathbf1_{\{\Lambda=0\}}f_c(B)$，
$Q_\infty(c)=1-E+f_c(-B-2L)E$。特别有任意端点下的总能量上盖 $\|v\|^2$，与频率无关。也可将右侧按 $c$ 的 $L^\infty$ 等价类读出，再取左侧给的连续代表。对 $c$ 积分，有限 $R,S$ 时两边即为 $2(k_v(S)-k_v(R))$。

当 $v\in E\mathscr K$ 且 $\ker\Lambda$ 的投影在 $v$ 上为零，整个 $(0,\infty)$ 上的逐频总量正是 $-B-2L$ 在 $v$ 上的谱分布函数与核
$\pi/(4\cosh^2(\pi c/2))$ 的卷积。若 $v\perp E\mathscr K$ 又无零长度分量，逐频总量恒为 $\|v\|^2$。两句均先取 $v\in\mathscr V$，去掉该域的读法见下文。

## 在伸缩轴上作一次交换

令 $g\in C_c^\infty(\mathbb R)$ 为实数值，取
$$
                 F(B)=\int g(c)f_c(B)\,dc .
$$
这是有界自伴算子，保持 $\mathscr V$，在该图上有界。具体在 $x=\log m$ 的酉表示中，$f_c(B)$ 的卷积核为
$$
        \tfrac12\delta_0(z)-\frac{i}{2\pi}
                         e^{icz}\operatorname{pv}\frac1{\sinh z},
                    \qquad z=x-y .
$$
可先对谱变量求导，因
$$
   \int_{\mathbb R} e^{izu} f_0'(u)\,du
                    =-\frac{z}{\sinh z}.
$$
令 $t=e^{\pi u}$，右侧由
$-\int_0^\infty t^{iz/\pi}(1+t)^{-2}dt=-\Gamma(1+iz/\pi)\Gamma(1-iz/\pi)$
得到。常数项用 $f_0(u)+f_0(-u)=1$ 固定。对 $g$ 积分后，非零处的核还乘 $\int g(c)e^{icz}dc$，故两端有 $e^{-|z|}$ 乘任意阶快降。

为核实图有界性，先在 $|z|\le1$ 对称截去原点。截断卷积是伸缩酉按带符号系数的积分，普通算子范数一致有界且强收敛，因零点只须固定截断的 $\operatorname{pv}(1/z)$，其对称截断的 Fourier 乘子为一致有界的正弦积分。将 $M$ 或 $\Lambda$ 移过伸缩酉只多乘 $e^{\pm z}$。减去原核后，零端由 $e^{\pm z}-1=O(z)$ 去奇，远端仍绝对可积。因此在两份图中强收敛。特别对
$$
              d=\tfrac i4[H,\kappa],\qquad H=M^2,\quad\kappa=\Lambda^2
$$
有 $[d,F(B)]=0$ 于 $\mathscr V$ 的型上，因为伸缩使 $H,\kappa$ 有相反齐次次数，$d$ 按型不变。可先对每份截断积分再取图极限。

在质量紧谱的普通向量间由上述卷积核可算
$$
       i[H,f_c(B)](x,y)
                =\frac1\pi\, e^{x+y} e^{ic(x-y)} .
$$
两个质量平方的差 $e^{2x}-e^{2y}=2e^{x+y}\sinh(x-y)$ 正好消去主值奇性。此式单独对 $c$ 只按分布使用。对 $g$ 积分后以 $\operatorname{Dom}M$ 的图连续性延拓，得
$$
  \boxed{\quad
         i[H,F(B)](z,z)
              =2\int g(c)\|(\mathscr F_M Mz)(c)\|^2\,dc .
        \quad}                                                       \tag{2}
$$
此处 $i[H,F(B)](z,z)$ 表示 $\langle z,i[H,F(B)]z\rangle$ 的型式，内积第二槽线性。

## 两份二次相位

对 $R>0$ 记 $w_R=e^{-iRH}v$，$\xi_R=e^{-i\kappa/(4R)}w_R$。由作用量稿，两者在 $\mathscr V$ 图连续。故
$$
    \int g(c)\langle v,Q_R(c)v\rangle dc
                       =\langle \xi_R,F(B)\xi_R\rangle .
$$
取 $R$ 导数，右边恰为
$$
       i[H,F(B)](\xi_R,\xi_R).
$$
确实令 $P=e^{i\kappa/(4R)}$，导数的 $w_R$ 项在 $\xi_R$ 上给
$i[P^*H P,F(B)]$，而外相位项给 $-i[\kappa,F(B)]/(4R^2)$。按 02 抛物线型，
$$
       P^* H P=H+d/R+\kappa/(4R^2).
$$
$\kappa$ 项消去，$d$ 项按上一节为零。对导数可先用 $\mathscr V,\mathscr V^*$。$w_R$ 在对偶图可微，由 $v\in\operatorname{Dom}M$ 及 $H$ 的谱表示。变参数的 $\kappa$ 相位对固定图向量在对偶图可微，由 $\operatorname{Dom}\Lambda$ 同理。该相位在两图上局部一致有界并强连续，故对 $\xi_R$ 及其二次配对可用乘积求导。

由 $T_R v=e^{i\pi/4}\mathcal U_{2R}^{-1}\xi_R$，
$$
       \|(\mathscr F_M M\xi_R)(c)\|
                     =(2R)^{-1}\|(\mathscr F_M M T_R v)(c)\|.
$$
代 (2) 后积分即得有限端点的 (1)。$M T_R v$ 在每个正紧 $R$ 段为连续的 Hilbert 向量族，故 Fourier 变换后可用联合可测代表。先对全部有理端点取共同满测集，再用非负积分及左侧连续性得所有有限正端点。最后由模谱稿 (1) 与单调收敛取两端。特别没有在整锥标准部分之外以一个未定义的生成元代替 $1-E$。

## 直积分与加权

定义
$$
     (\mathcal A v)(c,u)=(2u^2)^{-1/2}
                                  (\mathscr F_M M T_u v)(c).
$$
由 (1)，它连续延拓为
$$
          \mathcal A:\mathscr K\longrightarrow
           L^\infty\big(dc;\,L^2((0,\infty),du;\mathcal W)\big),
               \qquad \|\mathcal A\|\le1 .
$$
稠密性只需先用紧长度截断与质量型逼近，或直接用 08 [联络稿的共同图核](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)。对一般 $v$，此为整体图极限的记号，不要求 $M T_u v$ 逐个 $u$ 有定义。全部 (1) 以延拓后的右侧成立，由普通向量逼近及有理端点再穷尽即可。

对于 $0<a<\pi$，若 $\langle v,e^{aY_R}v\rangle$ 有限，则
$$
      \langle v,e^{aY_R}v\rangle-\langle v,e^{aY_S}v\rangle
       =\sin a\int_R^S\!\int e^{ac}\|(\mathcal A v)(c,u)\|^2dc\,du .
                                                                    \tag{3}
$$
$0<R<S\le\infty$，无穷端的第二项按 $Ev$ 读。用模谱稿 (6) 的标量积分于 $p_R-p_S$ 即得。负指数版本在 $S$ 端期望有限时同样成立，把 $a$ 换为 $-a$ 即可。不将两项无穷的差视为有限数。

## 在每个高度控制作用量密度

另设 $v,Bv\in\mathscr V$ 均有有限 $k(\infty)$，写 $\delta_v(R)=k_v(\infty)-k_v(R)$，$Bv$ 同理。则
$$
     \boxed{\qquad
       R^{-1}\|M T_R v\|^2
                  \le 4\sqrt{\delta_v(R)\delta_{Bv}(R)}=o(1).
        \qquad}                                                     \tag{4}
$$
令 $\theta_R v=R^{-1/2} M T_R v$，有 $\theta_R\mathcal U_a=\mathcal U_{1/a}\theta_{R/a^2}$。故
$$
       X_v(r)=\mathcal U_{e^{r/2}}\theta_{e^r}v
                    =\theta_1\mathcal U_{e^{-r/2}}v,\qquad
       X'_v(r)=-\tfrac i2 X_{Bv}(r).
$$
确实 $\theta_1$ 从 $\mathscr V$ 到底空间有界，由作用量稿的长度增长及固定抛物线相位图界。$\mathcal U_t v$ 对对数参数在 $\mathscr V$ 可微，因为 $Bv\in\mathscr V$，可将导数的积分公式在此图中使用。由作用量稿 (2)，
$$
       \int_{\log R}^\infty\|X_v(r)\|^2dr=4\delta_v(R).
$$
对 $Bv$ 同理。将范数平方的导数从 $\log R$ 积到无穷，以 Cauchy 控制即可得 (4)。

**状态。** (1) 给出所有频率的有界读数，频率全积分仍允许为无穷。尚未取得所有实际输入上的有限作用量。
