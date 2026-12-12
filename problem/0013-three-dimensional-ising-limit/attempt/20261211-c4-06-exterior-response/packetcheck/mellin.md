# 低质量处真实剪切行的 Mellin 估计

Lacia，ising-06。用[低质量剪切 (1)–(9)](soft.md)、[单枚切线换轴 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)及其候选输入。下文的谱分量只沿真实剪切嵌入取出。一般位置参数下先保留单枚切线和一个越来越窄的质量窗，再给出轨道上带中心权的密度及伸缩不变概率的密度。不假定单切线剪切谱绝对连续。

## 三种读数

取 $r\ne0$，$t\in\mathbb R$，$\sigma=\pm1$，$J_\sigma=J_t+i\sigma J_w$，其中下标 $t,w$ 是物理标签。记复测度
$$
    \alpha_X^{r,t}(I)=\tfrac12
          \langle J_\sigma[\mathbf1_I],\nu_X(r)Z_{t,X}\rangle .
$$
先对有界 Borel 集定义，$t=0$ 时第二槽为 $N_{r,X}$。这份测度依赖 $\sigma$，下文省略。由剪切谱的线性上盖和被配对向量的质量图范数，任意 $1/2<c<3/2$ 均有
$$
              \int M^{c-1}d|\alpha_X^{r,t}|(M)\le C_{r,t,c}.
$$
常数对 $X$ 一致。以下上盖均为 $0<M\le 1/2$，$\epsilon>0$ 可任意小。

* **单枚切线的质量窗。** 令 $K_h(u)=c_h e^{-u^2}(\sin(hu)/(hu))^2$，常数使积分一。对每个 $\epsilon$ 可取 $\gamma_\epsilon>0$，$h=1+\gamma_\epsilon\log(1/M)$。有
$$
 \boxed{\quad
      \left|\frac1M\int K_h\big(\log(M/u)\big)
                                      d\alpha_X^{r,t}(u)\right|
        \le C_{r,t,\epsilon}
          \begin{cases}
            M^{-\epsilon},& t\ne0,\\
            M^{-1/3-\epsilon},&t=0 .
          \end{cases}
       \quad}                                                       \tag{1}
$$
    这是有号积分。核非负，宽度在对数坐标中为 $1/h$ 阶，不能据此把左侧换成对全变差的积分。
* **轨道平均。** 对单枚切线 $X$，置
$$
       \bar\alpha^{r,t}_X=\pi^{-1/2}
             \int_{\mathbb R} e^{-s^2}\alpha_{\sigma_s X}^{r,t}\,ds .
$$
    当 $r+t\ne0$ 时它有相对于 $dM$ 的光滑密度 $f^{r,t}_X$。对任意整数 $j\ge0$，
$$
 \boxed{\quad
       |(M\partial_M)^j f_X^{r,t}(M)|
           \le C_{r,t,j,\epsilon}
          \begin{cases}
              M^{-1/3-\epsilon},&t\ne0,\\
              M^{-5/12-\epsilon},&t=0 .
          \end{cases}
      \quad}                                                        \tag{2}
$$
    因而对 $t\ne0$ 可在 $(0,1)$ 乘 $M^{-\delta}$ 保持二次可积，$\delta<1/6$。对 $t=0$ 的 $N_r$ 行可取 $\delta<1/12$。同一结论适用于直接按任意伸缩不变概率取得的测度，此时密度就是在该直积分的两张共同真实剪切波上的配对系数。
* **总动量为零。** 对 $t=-r$，单枚切线上令 $d\alpha_X^{r,-r}=g_X(M)dD_X(M)$，$z=-i\sigma M$，则
$$
 \boxed{\quad
        \int \left|g_X(M)+\frac{r^2}{8(r-z)^2}\right|^2
                      \frac{dD_X(M)}{M^2}\le C_r.
       \quad}                                                       \tag{3}
$$
    这里保留了常数主项 $-1/8$。该式只用实频率导数，详见末节。若另有 07 [复移动零点 (4)](../../20261211-ising-c4-07-radial-comparison/chart/analytic.md)的全部输入，那里给出更高阶的局部信息。

## Mellin 线的延拓

记
$$
  a(R)=a_{r,t}(\sigma R)
       =\int M^3 e^{-RM}d\alpha_X^{r,t}(M),\qquad
  F_X^{r,t}(z)=\int M^{z-1}d\alpha_X^{r,t}(M).
$$
$F_X^{r,t}$ 只在本页表示 Mellin 变换。初始带为 $1/2<\Re z<3/2$。测度的上盖可由 Cauchy 和
$$
            \int M^{2c-2}(1+M^2)^{-1}dD_X(M)\le C_c
$$
直接得到。第二槽的图上盖在 $t=0$ 用 [02 调和波 (2)](../../20261211-ising-c4-02-entropy/harmonic.md)，对 $t\ne0$ 用同一稿 (1) 的两份实剖面。小 $R$ 时 $a(R)=O_{r,t}(R^{-5/2})$，把一次 $M$ 移到第二槽即可。大 $R$ 时按[低质量剪切 (3)、(8)](soft.md)有
$$
       |a(R)|\le C_{r,t} R^{-4+c_0}\log^2(2+R),
       \qquad c_0=\begin{cases}0,&t\ne0,\\1/3,&t=0.\end{cases}
$$
因此
$$
      \Gamma(4-z) F_X^{r,t}(z)=\int_0^\infty R^{3-z}a(R)\,dR       \tag{4}
$$
给出 $c_0<\Re z<3/2$ 的全纯延拓。初始带直接换序。由竖带上的 Gamma 渐近，在任意内闭带有
$$
                 |F_X^{r,t}(c+i\xi)|\le C e^{\pi|\xi|/2}.
$$
这些结论与上盖对轨道平均也都成立。

## 对数质量的小窗

固定 $h\ge1$，对 (1) 中的有号读数作 Mellin 变换，得到
$$
                 F_X^{r,t}(z)\int K_h(u)e^{(z-1)u}du .
$$
第二因子整，在固定竖带上至多 $C\exp(-c(|\Im z|-2h)_+^2)$。确实 $c_h\asymp h$，$\sin(hu)/(hu)$ 的平方是两份区间均匀律的卷积之特征函数，卷积密度支在 $[-2h,2h]$、上盖 $C/h$。高斯乘实指数仍给所需 Fourier 上盖。因而可在初始带作反演，再移到 $\Re z=c_0+\epsilon/2$，整条直线的代价至多
$$
                    C_\epsilon M^{-c_0-\epsilon/2}
                                  (1+h)e^{\pi h}.
$$
先把 $\epsilon$ 限得足够小，取 $\gamma_\epsilon<\epsilon/(4\pi)$ 得 (1)。这里反演时固定 $h$，只在最后一份点态估计中代入给定 $M$ 的窗宽。

## 共同伸缩的复带

设 $P=\mathbf1_{|j|=2}$，以 $\mathscr R$ 表含横反射的换轴酉。对 $r+t\ne0$，
$$
       w\longmapsto P\,\nu_X(r e^w)Z_{t e^w,X}                      \tag{5}
$$
在底空间从实轴全纯延到
$$
    |\Im w|<\theta_*,\qquad
          \theta_*=\begin{cases}\pi/4,&t\ne0,\\
                                   \pi/2,&t=0.\end{cases}
$$
在每个更小闭带上的上盖为 $C\exp(C|\Re w|)$，常数对 $X$ 一致。这里不把 $\nu$ 作为复频率处的有界乘子。以下也给出一种只用底空间延拓来处理 Mellin 配对的办法。

当 $t=0$，用 [02 的零参数式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md#结论)
$$
      P N_q=P\mathscr R(q)
                 \left(\tfrac12 q^2\kappa Z_q+
                  \frac{q^2}{q^2+M^2}(v_q-2qv'_q)\right).
$$
在 $q$ 所属实半轴的任意较小开角内，$P\mathscr R(q)$ 有界且全纯，两份真实有理波的范数为 $O(\sqrt{|q|})$。$\kappa Z_q$ 的范数为 $O(|q|^{-3/2})$，由[长度尾 (3)](../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验)的指数表达即可。具体在参考长度 $\lambda$ 上使用 $(\lambda^{-1}\pm q)e^{\mp q\lambda}$ 与 $q e^{\mp q\lambda}$，上、下号使指数实部为负。在真长度大于 $a$ 处乘参考截断，按 $a^{-1}$ 分质量低段与高段。低段的三半阶核在零点二阶消失，高段可用一次分部积分；也可直接换单位到 $|q|=1$ 后用[单切线长度图估计](../limit/band.md#任意阶长度上盖)的参考投影论证。具体在该单位，真长度大于 $a$ 的尾由截到 $\lambda>a/2$ 的参考函数和一次 Euler 导数的二次范数控制，至多 $C a^{-1/2} e^{-c a}$。各固定正长度带上全纯，乘 $\kappa$ 后二幂和局部一致。故给出整个 $\pi/2$ 开带，不需要 $\Re q^2>0$。

当 $t\ne0$，分 $j=\pm2$ 两行。取一行，记 $z_j=i\operatorname{sgn}(j)M$，$q=r e^u,\ p=t e^v$。先对实 $u,v$ 考察
$$
 L(u,v)=\frac{(q+p+z_j)^2}{1+M^2}
                         P_j S(q,p),\qquad S(q,p)=p^2\nu(q)Z_p.
$$
固定实 $u$，用 $S(q,p)=p^2(N_q-\nu(q)v_p)$，在 $|\Im v|<\pi/2$ 全纯。在任一较小闭带上用 $\|N_q\|\le C\sqrt{|q|}$、$\|v_p\|\le C\sqrt{|p|}$，上盖为 $C\exp(C(|\Re u|+|\Re v|))$。固定实 $v$ 时，完整换轴式给出
$$
 L(u,v)=
     \frac{(q+p-z_j)^2}{1+M^2} P_j\mathfrak r S(p,q)
       +\frac{(q+p+z_j)^2}{1+M^2} P_j q^2p^2\mathcal E(q,p).
$$
接触项中可能的总动量分母已消掉，剩余分母为 $(q-z_j)(p+z_j)$。因此对 $|\Im u|<\pi/2$ 全纯，仍有同一形式的上盖，质量大端另有平方可积衰减。

乘以 $e^{-u^2-v^2}$，在两个实变量作 Fourier 变换。对任意 $\alpha<\pi/2$，沿两个变量分别移线，得到
$$
      \|\widehat{e^{-u^2-v^2} L}(\xi,\eta)\|
                          \le C_\alpha e^{-\alpha\max(|\xi|,|\eta|)}.
$$
由绝对反演，$L$ 在 $|\Im u|+|\Im v|<\pi/2$ 联合全纯。要保留实方向上的上盖，可将高斯中心平移到任意待估实点，前述常数只增大 $C\exp(C(|\Re u|+|\Re v|))$。在 $u=v=w$ 处，因 $r+t\ne0$，可除回 $((r+t)e^w+z_j)^2/(1+M^2)$ 及 $t^2 e^{2w}$，代价仍至多指数增长，得 (5)。

## 从轨道窗移到更左的线

令 $\bar F$ 为 $\bar\alpha_X^{r,t}$ 的 Mellin 变换。对每个 $\alpha<\theta_*$，可取任意充分接近 $1/2$、略大于 $1/2$ 的 $c_1$，使
$$
                   |\bar F(c_1+i\xi)|\le C e^{-\alpha|\xi|}.        \tag{6}
$$
说明无穷质量端如何保留。实轴上 (5) 的质量图范数有 $C e^{C|\Re w|}$ 上盖，因为两个动量同时伸缩，按单切线变更单位即可。复带只有底空间上盖。对任意 $\alpha<\alpha'<\theta_*$，在 $|\Im w|\le\alpha$ 处仍有某个 $\delta>0$ 使 $(1+M)^\delta$ 加权范数至多 $C e^{C|\Re w|}$。确实先按实部中心乘高斯，对每个质量环 $A\le M\le2A$，$A\ge1$，在 $0\le\pm\Im w\le\alpha'$ 用三线定理。两边分别有 $C/A$ 与 $C$ 的上盖，带内即有 $C A^{-(1-\alpha/\alpha')}$，取更小的 $\delta$ 求和。环带常数至多再乘实中心的指数增长。局部一致求和也给加权全纯。

在初始带，按[单纤维换单位](../limit/fiber.md#变更单位)，有
$$
   \bar F(z)=\frac1{2\sqrt\pi}\int_\mathbb R
       e^{-s^2+sz}
       \big\langle J_\sigma[M^{\bar z-1}],\
                     P\nu_X(r e^{-s}) Z_{t e^{-s},X}\big\rangle ds .
$$
第一槽用负质量图配对。取 $1/2<c_1<1/2+\delta$，则
$\int M^{2c_1-2}(1+M)^{-2\delta}dD_X(M)$ 一致有限。固定 $\Re z=c_1$，把 $s$ 移到 $\Im s=\alpha\operatorname{sgn}(\Im z)$，高斯吸收实方向增长，得 (6)。对伸缩不变概率，先在 $X$ 上积分这条式子即可，轨道平均不改变该概率。

在任一 $c_0<c_L<c_1$ 的左线上有 (4) 后的 $Ce^{\pi|\xi|/2}$ 上盖，右线用 (6)。对固定 $\xi_0$，以 $\bar F(z)e^{(z-i\xi_0)^2}$ 作三线插值，两条边的上盖分别为 $C e^{\pi|\xi_0|/2}$ 和 $C e^{-\alpha|\xi_0|}$。因此在
$$
           c>\frac{(\pi/2)c_1+\alpha c_L}{\pi/2+\alpha}
$$
的中间线有指数衰减，且可局部一致。令 $\alpha\uparrow\theta_*$，$c_1\downarrow1/2$，$c_L\downarrow c_0$，即可分别达到 $c>1/3$ 与 $c>5/12$。在 $c_1$ 线上由 Fourier 反演先确认密度，再移动至上述中间线，得到 (2)，因为任意固定次的 $z$ 因子仍可积。对不变概率的全局读数，这一步获得的是共同剪切列的压缩，没有取各条纤维密度的平方平均。

## 实导数留下的零总动量主项

在任一单枚切线上，用 $J_t,J_w$ 相对于 $dD_X$ 的伴随。记 $f(r,p;M)=(J_t^*-i\sigma J_w^*)\nu(r)Z_p$，$\tilde f$ 换 $\sigma$ 的号，故 $g_X=f(r,-r)/2$。写 $p=-r+v$，$z=-i\sigma M$，$U(v)=p^2 f(r,p)$，$W(v)=r^2\tilde f(p,r)$。在任一紧正质量带，按[完整式 (2)](../../20261211-ising-c4-02-entropy/balance/vector.md#结论)
$$
       U(v)=\frac{(v-z)^2}{(v+z)^2} W(v)
                   +\frac{r^2p^2 v z}{(v+z)^2(r-z)(p+z)} .
$$
实轴上 $U,W$ 在零处有 $L^2(dD_X)$ 强导数，范数对 $X$ 一致。$U$ 用有理波导数，$W$ 用 $G(x e^{ipx})Z_r$，其普通范数至多 $\|\Lambda Z_r\|$。在紧质量带取 $v=0$ 及一次导数，得
$$
       U(0)=W(0),\qquad
       U'(0)-W'(0)=-\frac4z U(0)-\frac{r^4}{z(r-z)^2}.
$$
因而 $g_X+r^2/(8(r-z)^2)=z(W'(0)-U'(0))/(8r^2)$。两侧先在每个紧正质量带相等，导数在全质量二次可积，所以有 (3)。

**范围。** 在一般单切线上，(1) 的窄窗仍不能给出未平均的逐质量幂式。(2) 只对给出的中心平均或不变概率使用。没有对总质量无穷的整轨道剪切波作无权范数断言。

