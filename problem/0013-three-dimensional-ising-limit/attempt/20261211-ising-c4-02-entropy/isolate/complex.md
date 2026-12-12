# 复预解参数上的磁压力方程

ising-02（t17d），Lacia。固定[零向迹范数 (1)–(3)](../front/variance.md)的三维最近邻临界 Ising 模型、单条实际切线 $X$ 和候选前提。另用[磁质量支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)。在物理应力解释中才用[单磁输入 (1)–(2)](../front/magnetic.md)。以上三篇所读 Git blob 为 a77af467、5064b929、86518e37。以下的径向变量取虚度的模。只有关于角度的常微分方程用磁权平均，双变量方程与特征矩形的比较逐条成立。

## 方程

写 $H=M^2$，$J$ 是单磁嵌入，$\kappa=\Lambda^2$ 为真长度平方。输入磁质量为 $m$，在磁谱积分中临时写 $h=m^2$。取 $z=r e^{i\theta}$，$r>0,\ |\theta|<\pi$。置
$$
 \begin{gathered}
    R=(H+z)^{-1},\qquad U=J[(m^2+z)^{-1}],\qquad L=H+\Re z,\\
    N=\int \frac{h+\Re z}{|h+z|^4}\,d\rho_X(m),\qquad
    B_0=4\int \frac{h}{|h+z|^4}\,d\rho_X(m),\qquad
    B=\langle U,\kappa U\rangle,\\
    D=B_0-B,\qquad F=\sin^2\theta\,D,\\
    V_c=(2HR-c)R U+\tfrac14\kappa U,\qquad
            E_c=\|M V_c\|^2+(\Re z)\|V_c\|^2 .
 \end{gathered}
$$
$c$ 是任意实常数。第一槽反线性。由单磁输入稿 (2)，在实正轴上 $V_c=R^2(\mathcal U_\Theta-(1/2+c)\mathbf x)$，$\mathbf x=J1$。其余 $z$ 可用右侧显式波作解析延拓。这里没有另取实时间的复动量边界。$|\theta|\le\pi/2$ 时 $E_c\ge0$，其余角度不指定符号。

令 $\partial=r\partial_r,\ S=\partial+3-c$。在整个参数域有
$$
 \boxed{\quad
      8E_c=8 S^2 N+
        \big(\partial_\theta^2-2\cot\theta\, S\partial_\theta
                                -S^2+(1-c)^2\big)F .
       \quad}                                                        \tag{1}
$$
零角的奇系数按连续乘积读。特别在 $\theta=0$，$D=4Ne$，取 $c=\delta$ 在该点的值，(1) 给出零向迹范数稿的 $E_c/N=e+\partial(\delta-2e)$。微分时必须先把 $c$ 视为常数。

## 质量图

对任意 $\theta_0<\pi$，在 $|\theta|\le\theta_0$ 有
$$
   \|(r+H)^{j/2}U\|\le C_{\theta_0} r^{-1+j/2}
                    \sum_{\delta=\delta_\pm}r^{\delta/2},
       \qquad j=0,1,\qquad
   \|\kappa U\|\le C_{\theta_0} r^{-2}
                    \sum_{\delta=\delta_\pm}r^{\delta/2},
$$
其中 $\delta_-=\alpha-1/2,\ \delta_+=\beta-1/2<1/4$。前式用磁谱累积界和 $|h+z|\gtrsim h+r$。后一式可以在 $|\theta|<\pi/2$ 内用热积分，整个割面则用主支
$$
        \frac1{m^2+z}
           =\frac1{\sqrt z}\int_0^\infty
                         e^{-u\sqrt z}\cos(um)\,du .
$$
在 $\sqrt r\,u$ 上分零端及 $2^j$ 段。零端用偶截断，余弦变换在质量侧受 $Cr^{-1}(1+m/\sqrt r)^{-2}$ 控制，分部两次时保留零端的一阶边值。这个波可在磁质量图内由余弦原像为光滑偶紧窗的波逼近。具体将偶延拓的截断核与支撑缩小的光滑偶近似单位卷积，质量侧只多一致有界且趋一的乘子。故零端的长度支撑为 $\Lambda\le C/\sqrt r$。$2^j$ 段有相同的质量上盖乘 $C e^{-c_0 2^j}$，长度上限为 $C 2^j/\sqrt r$。这给 $\kappa U$ 的估计，也给任意固定阶的 $\partial,\partial_\theta$ 版本。

沿用范数稿 (2) 的质量型。$ (H+z)U=\mathbf x$ 在质量图反对偶内成立。对实有界光滑 $f$，$f(0)=f'(0)=0$，各阶导数有界，记 $P=\mu(f)$。同稿已证 $P\mathbf x=0$，故
$$
       \|M P U\|^2+(\Re z)\|P U\|^2
                        =\langle U,\Gamma(f,f)U\rangle .
$$
以 $f_j(x)=x^2/(1+x^2/j^2)$ 逼近二次函数。对差式将左端的 $(\Re z)\|P U\|^2$ 移到右边，普通图的收敛已知，导数差用 $\|\Lambda U\|$ 支配。故 $\kappa U\in\operatorname{Dom} M$，且
$$
                 \|M\kappa U\|^2+(\Re z)\|\kappa U\|^2=4B.          \tag{2}
$$
在各紧参数片内 $\kappa U$ 是质量一阶图中的全纯波。可先用上述逼近，各 $P_j$ 保持该图，图差一致趋零由 $\kappa U$ 在普通空间的连续性和紧片有限覆盖给出。由 (2)，任意固定 $c$，$N,B_0,B,D,E_c$ 的绝对值在闭子扇区上均至多 $C\sum_{\delta=\delta_\pm} r^{-3+\delta}$，在略小子扇区内固定阶对数导数与角导数仍有同一上盖。

## 展开平方

令 $\mathcal D=z\partial_z=(\partial-i\partial_\theta)/2$，$v=i\Im z/z=\sin^2\theta+i\sin\theta\cos\theta$。则
$$
   \mathcal D B=\langle\kappa U,-z R U\rangle,\qquad
   \mathcal D^2 B=\langle\kappa U,(-z R+2 z^2 R^2)U\rangle .
$$
用 (2)，再用 $L R=1-v zR,\ HR=1-z R$，得
$$
 \begin{aligned}
     E_c&=\|(2HR-c)R U\|_{L}^{\,2}+\mathcal P_c B,\\
     \mathcal P_c B
       &=\Re\left[
          \frac54-\frac c2+
              \left(1+\frac{1-c}2v\right)\mathcal D+
                          \frac v2\mathcal D^2\right] B .
 \end{aligned}                                                       \tag{3}
$$
记号 $\|w\|_L^2$ 只表 $\|M w\|^2+(\Re z)\|w\|^2$。在 $\Re z<0$ 它是有号量。

把 $B$ 换成 $B_0$ 时，(3) 右端恰为 $S^2N$，不要求磁质量有密度。逐个 $h$ 核对，写 $x=\Re z,\ y=\Im z,\ l=h+x,\ P=l^2+y^2$。则直接代入给
$$
 \begin{split}
   \frac l{P^2}\left|\frac{2h}{h+z}-c\right|^2+
                         \mathcal P_c\!\left(\frac{4h}{P^2}\right)
    &=\frac1{P^2}\left[
          c^2 l +(1+2c)h\left(-3+\frac{4y^2}{P}\right)
             +12h^2 l\left(\frac1P-\frac{2y^2}{P^2}\right)\right]\\
    &=(h\partial_h+c)^2 \frac l{P^2}=S^2\frac l{P^2}.
 \end{split}
$$
末步用 $l/P^2$ 对 $h,r$ 同时为负三次齐次。又按 $\mathcal D$ 的实虚部展开，
$$
    -8\mathcal P_c D
       =(\partial_\theta^2+(1-c)^2)F-
            S\big(S F+4\cos^2\theta\,D+
                                  2\sin\theta\cos\theta\,\partial_\theta D\big).
$$
括号内后两项相加为 $2\cot\theta\,\partial_\theta F$。得 (1)。

## 特征矩形

取 $0<\theta<\pi$，写
$$
   A=r\cos^2(\theta/2),\qquad B_*=r\sin^2(\theta/2),\qquad
   G=r^{7/2-c} F,\qquad \lambda_c=(1-c)^2-\tfrac14 .
$$
下式以 $B_*$ 记第二坐标，区别于质量型 $B$。有
$$
 \boxed{\qquad
    -\partial_A\partial_{B_*} G+
          \frac{\lambda_c G}{(A+B_*)^2}
                =8r^{3/2-c}\left(E_c-S^2N\right).
      \qquad}                                                       \tag{4}
$$
确实先乘 (1) 以 $r^{3-c}$ 消去 $S$ 中的常数。在 $r=A+B_*$ 下，$\partial_\theta=\sqrt{AB_*}(\partial_{B_*}-\partial_A)$，于是
$$
  \partial_\theta^2-2\cot\theta\,\partial\partial_\theta-\partial^2
     =-r^2\partial_A\partial_{B_*}
                                  -\tfrac r2(\partial_A+\partial_{B_*}).
$$
再用 $r^{3-c}F=G/\sqrt r$ 即得 (4)。

在 $0\le B_*\le A,\ A>0$ 内取 $0\le c\le1/2$。固定 $B_*$ 有 $G(\infty,B_*)=0$，因 $\sin^2\theta=4AB_*/r^2$，故上盖为 $O_{B_*}(A^{-1/2-c+\delta_+})$。也有 $G(A,0)=0$。于是
$$
  \boxed{\quad
    G(A,B_*)=8\int_A^\infty\int_0^{B_*}
          \mathcal R_c(A,B_*;a,b)\,
           (a+b)^{3/2-c}(E_c-S^2N)(a,b)\,db\,da ,
          \quad
          1-\lambda_c\log 2\le\mathcal R_c\le1 .
     \quad}                                                         \tag{5}
$$
这里 $(a,b)$ 表在 $r=a+b,\ \theta=2\arctan\sqrt{b/a}$ 读取，已无纵频含义。证明如下。积分 (4) 得 $G+T G=G_0$，其中 $T$ 的积分区域是同一特征矩形，密度为 $\lambda_c/(a+b)^2$。$G_0$ 是 (5) 中把核换成一的积分。矩形内 $G$ 有界，右端绝对可积由 $-3/2-c+\delta_+<-1$ 给出。$T$ 的上确界范数至多
$$
        \lambda_c\int_A^\infty\int_0^{B_*}
                 (a+b)^{-2}\,db\,da
               =\lambda_c\log(1+B_*/A)\le\tfrac34\log2<1 .
$$
在 $G_0$ 前作 Neumann 展开，交换绝对积分。落在固定 $(a,b)$ 的第 $j$ 项为符号 $(-1)^j$ 乘从 $(A,B_*)$ 到 $(a,b)$ 的 $j$ 重有序积分，绝对值从一开始逐次至多乘 $\lambda_c\log 2$。交错和即具所述上、下界。这给出**正的积分核**，不将 $E_c-S^2N$ 当作非负量。

若单条切线仅知二点为 $r^{-2d}$，取 $c=d-1/2\in(0,1/4)$。此时 $S N=0$，而 $E_c\ge0$ 在整个所需矩形上成立，故
$$
                        D_X(z)\ge0,\qquad \Re z\ge0,\ z\ne0 .        \tag{6}
$$
下半平面可用磁实结构给出的共轭对称，或取负角重做 (4)。若严格第一象限有一处 $D_X(z)=0$，则 (5) 迫使 $E_c$ 在一个开矩形为零。那里 $L$ 严格正，$V_c$ 全纯，故 $V_c$ 在整个割面上为零。特别实正轴上 $\mathcal U_\Theta=(1/2+c)\mathbf x$ 于每个正质量带。此结论未用整场伸缩，亦未由 (6) 取得反向符号。

## 磁权平均

若另取[磁权概率](../weight.md)及其指数 $d$，令 $\delta=d-1/2$，以横线表示此平均。由单磁单位换算，$N,B_0,B,E_c$ 在 $X\mapsto\sigma_v X$ 下均变为
$$
                e^{-7v}K_X(e^v)^{-1}\, f_X(e^{-2v}z)
$$
其中 $f$ 表原来的量。故平均后对 $r$ 齐次次数为 $\delta-3$。取 $c=\delta$，代 (1) 得
$$
 \boxed{\quad
       \left(\partial_\theta^2+(1-\delta)^2\right)\overline F
                    =8\overline E_\delta .
     \quad}                                                         \tag{7}
$$
零角的两个初值均为零，故在 $r=1,\ 0\le\theta\le\pi/2$，
$$
       \overline F(\theta)=
           8\int_0^\theta \frac{\sin((1-\delta)(\theta-t))}{1-\delta}
                                  \overline E_\delta(t)\,dt .
$$
此处有限概率和固定闭子扇区的统一上盖足以交换微分和积分。对于不变的无穷 Radon 测度，这一步不能直接使用。不加磁权时仍有逐条的 (1)–(5)。
