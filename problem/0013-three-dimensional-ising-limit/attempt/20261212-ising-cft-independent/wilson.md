# 两种实际二点中的真空热系数与其它偶态

沿用[径向渐近 (1)–(5)](radial.md)的额外 E 及其输入。取 $k=\sigma,\epsilon$，$d_k=\sigma_*,e$，$z_\pm=\pm n/2$，$|n|=1$。记
$$
 \begin{aligned}
     G_\sigma(r)&=E_{\kappa,s}\sigma(r z_-)\sigma(r z_+),\\
     G_\epsilon(r)&=\langle\epsilon(r z_-);\epsilon(r z_+)
                                                      \rangle_{\kappa,s},
       \qquad
       G_{k,0}=G_k\text{ 在临界零场的值}.
 \end{aligned}
$$
磁项未截断，热项截断。临界两点单位为 $m^2,A$，有
$$
     \langle k(z_-)k(z_+)\epsilon(x)\rangle_0
               =B_k A\, |x-z_-|^{-e}|x-z_+|^{-e},
\quad
      B_\sigma=B>0,\qquad
      B_\epsilon=f_{\epsilon\epsilon\epsilon}\sqrt A .
$$
并未确定 $B_\epsilon$ 非零。设 $\mathcal L$ 为**旋转不变、翻号偶**的临界球面能级中 $e<\lambda\le y=3-e$ 的集合。保留等号。$p=3-2e\ne0$ 时，有某个 $\delta>0$ 使
$$
 \boxed{\quad
  r^{2d_k}(G_k(r)-G_{k,0}(r))
    = B_k\,r^e\,\partial_\kappa\widehat\Pi
       +B_k\,\kappa A I_e\,r^y
       +\sum_{\lambda\in\mathcal L}a_{k,\lambda}\,r^\lambda
       +O(r^{\max(e,y)+\delta}) .
       \quad}
 \tag{1}
$$
$I_e$ 是[临界三点积分 (4)](expansion.md)。额外和式只可能在 $e<3/2$ 出现，各系数是临界两点态在该能级的投影与**同一份实际外向量**的配对。即使正好有 $\lambda=y$，也可按正交谱投影区分外向量分量和 (1) 的真空系数。没有凭单个标量渐近就把相同幂的两份贡献拆开。

$p=0$ 时，$\mathcal L$ 为空，取[立方截止常数 (5)](expansion.md)，则
$$
 \boxed{\quad
     r^{2d_k}(G_k-G_{k,0})
          =B_k r^e[\partial_\kappa\Pi_X+
                              \kappa(b\log(1/r)+J_*)]+O(r^{e+\delta}) .
          \quad}
 \tag{2}
$$
这是两类二点用同一能量读数及同一扣除约定的公式。与 [Caselle 等 (6)–(9)](https://arxiv.org/pdf/1605.05133#page=2) 的热扰动比较时，用热两点单位一、外场零及其温差符号。只有在排除额外和式或证明相关系数为零时，(1) 才在 $p>0$ 给只含文献这两种修正的表达。

## 截止在物理单位球的线性问题

取[外端 (1)](outside.md)的有限截止 $M=1$，只在单位球内开热表 $\tau$，不开磁表，取 $\tau=0$ 的一阶导数 $k(r)=\partial_\tau w_1(r)|_0$（此小节 $k(r)$ 是向量）。归一分母和[拼接标量](glue.md)均无一次项。按半径 $r$ 换尺，外端为
$$
           k(r)=r^y\int_{1<|x|<1/r} [\epsilon(x)]_{\rm out}\,d^3x .
 \tag{3}
$$
靠近单位球面取 Hilbert 范数极限。积分的平方范数为热标与反演热标的跨面对，因 $4-2e>0$ 收敛。也可先与临界内球磁柱配对，由[球壳 (1)](annulus.md)的导数与稠密性确定。外点向量是 $|x|^{-2e}[\epsilon(x/|x|^2)]_{\rm in}$。内点热态只含 $D=e+j$，$j\in\mathbb N_0$。事实上由[径向核](primary.md#径向谱中的位置)，半径 $\rho<1$ 的内点态 $\psi$ 有
$$
         \langle\psi,S_v\psi\rangle
                  = A e^{-e v}(1-\rho^2 e^{-v})^{-2e}.
$$
幂级数及 Laplace 变换的唯一性即给此支撑。$j=0$ 投影为 $\sqrt A|\epsilon\rangle$。因此 (3) 无 $e$ 以外的 $D\le\max(e,y)$ 分量，因为 $1<e,y<2$。注意这句话只说**谱投影**，并未声称向量的 $r^y$ 次系数只能在低能空间。

(3) 满足一步递推
$$
        k(r\exp(-1))=S_1 k(r)+r^y
                               (\partial_1 T_1)(0,0)\Omega .
$$
其展开也可按[递推证明](recursion.md)作，或将 (3) 按固定比壳分割。在 $D>e$ 的上述支撑中，$D\ge e+1>y$，远尾按 $r^{e+1}$ 控制。具体用 $|x|\ge2$ 时内点与原点态之差的范数 $O(1/|x|)$，由径向核立得。$D=e$ 的系数恰为
$$
       4\pi\sqrt A\ r^y
       \begin{cases}
           (r^{-p}-1)/p,&p\ne0,\\
           \log(1/r),&p=0.
       \end{cases}
$$

## 真正的齐次外端

在所需的阶数以内，(1) 的两个参量 $\kappa r^y,s r^h$ 仅有前者的一阶能参与，因为 $h>2$、$2y>2$。取外端偶部，由[递推 (3)](recursion.md)及最小非平凡偶谱 $e$ 得
$$
   w_{\rm even}(r)=
        \Omega+\kappa k(r)+r^e\,c_\epsilon|\epsilon\rangle
              +\sum_{\lambda\in\mathcal L} r^\lambda v_\lambda
              +O_{\mathcal H}(r^{\max(e,y)+\delta}) .
 \tag{4}
$$
理由是温度保持奇偶，$e+y=3$。一次驱动只能来自 $\Omega$，恰被 $\kappa k(r)$ 去掉，其余在这些阶数上只剩齐次解。即使有 $D=y\ne e$，由于 (3) 的谱支撑，该方向无一次共振对数。临界径向谱局部有限，所有略高幂乘对数都可吸收入某个正 $\delta$。$v_\lambda$ 为相应的不变偶向量。$e=y$ 时 (4) 的 $\kappa k(r)$ 保留已计算的共振，$c_\epsilon$ 是余下的常数。

令 $f_k$ 为临界两点的径向态，磁点取原始积，热标取扣了真空协方差的积。热标定义由[球内 (4)](glue.md)在零表相应两次求导。于是
$$
           \langle f_k\mid\epsilon\rangle=B_k\sqrt A,
           \qquad a_{k,\lambda}=\langle f_k,v_\lambda\rangle .
$$
(4) 与内球的 Taylor 展开相乘，热热累积量由[外端 (4)](outside.md)读出，两个热一阶项的乘积只从 $2\min(e,y)>\max(e,y)$ 开始（共振容许对数），故此处可略。单热项为偶读数，磁源第一次也要付 $h>2$。从真空及 $\kappa k(r)$ 与内球一阶变动得到的合量就是物理单位球热表在临界的一次导数，满足下式。
$$
             \kappa r^y B_k A
              \int_{|x|<1/r}|x-z_-|^{-e}|x-z_+|^{-e}\,d^3x .
 \tag{5}
$$
$k=\epsilon$ 时由三次导数取得真空热三点，线性和二次真空扣除均不改变三次导数。两枚指定热点已分开，活动点碰到任一热点时热三点仅有可积的 $|x-z_\pm|^{-e}$ 奇性。其余贡献为 $r^e c_\epsilon B_k\sqrt A$ 和上面的有限和。此步单独计算了真空驱动，没有将全部短距余项都归于临界三点。

## 匹配有限部

(5) 用球形截止计算[一次积分 (4)–(5)](expansion.md)。$p\ne0$ 时得 $\kappa B_k (4\pi A\,r^e/p+A I_e r^y)$，误差 $O(r^{e+2})$。加上 $c_\epsilon$ 后的 $r^e$ 项可在 $k=\sigma$ 处由[实际格点有限部 (2)](expansion.md)识别为 $B_\sigma\partial_\kappa\widehat\Pi$，因 $B_\sigma>0$。$p<0$ 时先扣掉已知 $r^y$ 项，$p>0$ 时其余项都高于 $e$。同一 $c_\epsilon$ 和同一球形积分常数按 $B_k$ 成比例，故对热二点也成立，证 (1)。$p=0$ 时同法先读对数，再用磁二点的有限常数换回立方约定即得 (2)。

上述论证不以外场的解析性代替径向谱条件，也未使用某个数值临界维数来改变能级顺序。
