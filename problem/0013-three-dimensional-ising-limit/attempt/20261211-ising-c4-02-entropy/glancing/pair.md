# 闭图首项的两枚径向向量

Lacia，ising-max-02。沿用[逆权闭图 (1)–(6)](graph.md)（Git blob 83e7428075b2）、[参考 Hankel 序 (1)–(4)](order.md)和 t16w [整数速度的余弦证明][integer]（f76b86f2c981）及各自实际切线、候选前提。在一份逆权直积分，$L_r^0$ 为真实长度至多 $r$ 和静止零行的交。$U_s=e^{isD}$，$U_s M U_s^*=e^s M$，$\delta$ 和 $z_r$ 取该稿约定，$z=z_1,\ B=\|z\|^2$。以下相位吸收在第二槽。

## 共同图空间

固定 $\lambda>0$，定义
$$
 \mathcal G_{\lambda,r}=
    \left\{(v,\sqrt\lambda\, w):
         v,w\in L_r^0,\quad
         e^{-\pi D} e^{irM}v=e^{i\pi\delta}e^{-irM}w\right\}.
                                                                    \tag{1}
$$
给出等式时总包括指数域。两份空间上的质量均为 $M$，记成 $\mathbb M=M\oplus M$，$U_s$ 在两份同样作用。则
$$
 \boxed{\begin{aligned}
     U_s\mathcal G_{\lambda,r}&=\mathcal G_{\lambda,e^s r},\\
     \mathcal G_{\lambda,r}&\subset\mathcal G_{\lambda,R}
                                                   &&(r\le R),\\
     \cos(t\mathbb M)\mathcal G_{\lambda,r}
                   &\subset\mathcal G_{\lambda,r+|t|},\\
     \langle z_r,v\rangle&=\langle z_r,w\rangle
                       &&((v,\sqrt\lambda w)\in\mathcal G_{\lambda,r}).
 \end{aligned}}                                                     \tag{2}
$$
初式由换单位。后两种包含使用
$$
      e^{-\pi D}e^{iaM}y=e^{-iaM}e^{-\pi D}y
                        \qquad(a\ge0,\ y\in\operatorname{Dom}e^{-\pi D}).
$$
证明可将 $U_s e^{iaM}y=e^{ia e^s M} U_s y$ 的右侧延至 $0<\Im s<\pi$，第一因子是收缩，第二因子的范数由指数图两端控制。在 $D$ 的有界谱段配对后由下边唯一性和上边连续值得等式，穷尽得域。对余弦用 $a=|t|\pm t$ 后相加。末式是[闭图 (2)](graph.md#闭图)换尺度。于是有相容首项泛函，取 (2) 两值中的任一个。它在余弦传播下不变。图空间右连续，由指数算子闭性及两边的普通极限即可。零端交为零，在闭并上定义长度谱族，闭并约化 $\mathbb M$，因余弦族均保持它。

## Riesz 代表

用前稿的 $A,\zeta,J(\lambda)$，写
$$
   u=(1+\lambda A^*A)^{-1}\zeta,\qquad
   w=e^{-i\pi\delta}Au,\qquad
   u_r=r^\delta U_{\log r}u,\qquad w_r=r^\delta U_{\log r}w .
$$
则 $Z_r=(u_r,\sqrt\lambda\,w_r)$ 是 (1) 的首项 Riesz 代表，故
$$
  \boxed{\qquad
      \langle Z_R,\cos(t\mathbb M)Z_r\rangle
                      = J(\lambda)r^{2\delta}
       \qquad(0<r\le R,\ |t|\le R-r) .
         \qquad}                                                   \tag{3}
$$
在单位半径，首项为 $\langle z,v\rangle$，由闭型预解定义直接验证 Riesz 式。相容与 (2) 即得 (3)。特别在 $\lambda=1$，$w=C_W u$。因为 $(v,w')\mapsto(C_W w',C_W v)$ 在该图上为反酉对合，首项取共轭，故 Riesz 代表被固定。

令 $d\mu_\lambda(r)=d(J(\lambda) r^{2\delta})$，得等距
$$
      \mathcal E_\lambda:L^2(d\mu_\lambda)\longrightarrow
                              \mathcal K_0\oplus\mathcal K_0,\qquad
      \mathcal E_\lambda\mathbf1_{[0,r]}=Z_r .
$$
对光滑实紧窗 $g$ 在零端附近常值，有
$$
           \|\mathbb M \mathcal E_\lambda g\|^2
                                      \le\int |g'|^2d\mu_\lambda .  \tag{4}
$$
说明上盖只用余弦。取 $R$ 严格大于支撑，$g$ 作用在 (1) 的长度谱族，$g Z_R=\mathcal E_\lambda g$。对 $D_h=2(1-\cos(h\mathbb M))/h^2$，$\langle Z_R,D_h g^2 Z_R\rangle=0$，因为传播后仍在较大带且首项不变。故 $\langle g Z_R,D_h g Z_R\rangle$ 只剩双对易子的一半。按整数速度稿用余弦传播推出该双对易子极限为 $|g'|^2 T,\ 0\le T\le1$，只用该稿的余弦段，不需引入转动。由 Fatou 给 (4)。

## 单侧频率

取有号的
$$
          q_\lambda(t)=\frac{|t|^{-2\delta}}{J(\lambda)}
             \begin{cases}
                 u_{|t|},&t>0,\\
                 w_{|t|},&t<0 .
             \end{cases}
$$
则有
$$
  \boxed{\quad
      \operatorname{supp}\mathcal F_t(e^{itM}q_\lambda(t))
                 \subset[0,\infty),\qquad
      \operatorname{supp}\mathcal F_t(\mathbf1_{M\le L}q_\lambda(t))
                 \subset[-L,\infty).
          \quad}                                                   \tag{5}
$$
直接以[单积分稿 (2)](strip.md#一枚向量)的 Mellin 计算，$a=1-\delta+ip$，负频率处的两项系数为 $e^{i\pi a/2},e^{-i\pi a/2}$。因 $-e^{i\pi a}=e^{-i\pi\delta} e^{-\pi p}$，(1) 正好给消去。该计算先在 $D$ 有界谱段上用 $\epsilon$ 正则，穷尽后在严格负频支撑的测试上成立，原点无须分类。第二式按质量窗分片移频。对 $\lambda=1$，$q_1(-t)=C_W q_1(t)$，这只给 Fourier 的实结构，不给偶性。

若某个 $\lambda>0$ 恰有 $u=w$，则 (5) 给双向支撑，两份相同的径向向量在配对 $(u,\sqrt\lambda\,u)$ 中只差正常数。单槽 $u_r$ 的 Gram 质量为 $J(\lambda)r^{2\delta}/(1+\lambda)$。用 (4) 除以 $1+\lambda$，接[Hankel 序 (4)](order.md#二次矩排除严格谱移)，得单槽参考质量等距交织。这一步只给一个参考子空间的交织，未说明 $u$ 等于 $z$ 的固定倍数。更具体的二点后果见[中心极化](equal.md)。

[integer]: ../../20261211-conformal-locality/horizon/integer.md#由余弦构造主项
