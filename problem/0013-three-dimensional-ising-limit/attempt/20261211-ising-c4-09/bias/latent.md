# 加一份和报告后的两层比较

本端 ising-c4-09，Lacia。给出不需要层间指数矩的另一种方法。任一层的全部微观自旋都可作读数。核心是从真实的差报告后验开始，再给出一份和报告，之后两层恰好条件独立。下文也允许任意实场。

## 有限表

令 $X,Y$ 为各层在同一有限坐标表上的信号，单个坐标为一枚自旋乘非负数，同层内可重复。初始联合概率 $P$ 由两层独立零场铁磁模型加任意有限实场及非负作用 $t\langle X,Y\rangle$ 得到，$t>0$。写 $P_X,P_Y$ 为它的边际，允许有未报告的隐藏站。令

$$
      M=\|\operatorname{Cov}_{t,0}(X+Y)\|_{\rm op},\qquad
      M_X=\|\operatorname{Cov}_{0,0}(X)\|_{\rm op}
$$

以及相同约定的 $M_Y$。第一个下标是接触强度，第二个是实场。置

$$
      L=\frac{e^{2Mt}-1}{2Mt},\qquad
      c_X=tLM_X,\qquad \rho_X=\sqrt{c_X/(1+c_X)}                    \tag{1}
$$

和相同的 $c_Y,\rho_Y$。零分母取连续约定。以下假设两层均有非恒定坐标，否则没有作用可直接独立。

给定全部自旋后，加入 $Z=W+\sqrt t(X+Y)$，$W$ 是独立标准高斯。记 $T_X F=E[F\mid Z]$，$F$ 是只读第一层的函数。则

$$
 \boxed{\begin{aligned}
   \operatorname{Ent}(T_X F)&\le \rho_X^2\operatorname{Ent}(F)
                                             &&(F\ge0),\\
   \operatorname{Var}(T_X F)&\le\rho_X^2\operatorname{Var}(F)
                                             &&(F\text{ 为实值}),\\
       |\operatorname{Cov}(F,G)|&\le\rho_X\rho_Y
               \sqrt{\operatorname{Var}(F)\operatorname{Var}(G)}
                                             &&(G\text{ 只读第二层}).
 \end{aligned}}                                                     \tag{2}
$$

这里 $\operatorname{Ent}(F)=E F\log F-E F\log E F$。第二行由第一行在常数一附近取二阶变分得到。特别地，从一层通过实际条件核生成另一层，输入相对边际的相对熵只剩至多 $\rho_X^2$ 倍。该说法对所有绝对连续输入成立，因为条件期望给出输出密度。

## 和报告的对数 Sobolev 常数

给定 $Z$ 后，似然的二次项中 $-t\langle X,Y\rangle$ 恰好消去层间作用，$\|X\|^2,\|Y\|^2$ 都是常数，故后验是两份实场概率的乘积。在达到终态前，按 $Z_s=s(X+Y)+W_s$ 观察到 $s\le t$，剩余的接触仍非负，强度为 $t-s$。因此创新方程的漂移

$$
             b(s,z)=E[X+Y\mid Z_s=z]
$$

对 $z$ 的 Jacobian 恰为条件协方差，其算子范数至多 $M$。对任意单位实向量，先取各坐标绝对值，再用实场协方差上盖和零场 GKS 补键即得。与 t13s [单层密度稿的观测过程](../../20261211-tangent-uniqueness/entropy/density.md)相同，$Z_t/\sqrt t$ 是高斯输入的 Lipschitz 映射的分布极限。更精确地，Euler 时间步长 $\delta=t/n$，每步把此前差放大至多 $1+M\delta$，新增标准高斯差乘 $\sqrt\delta$。末点除以 $\sqrt t$，输入的 Lipschitz 常数平方至多

$$
              \frac\delta t\sum_{j=0}^{n-1}(1+M\delta)^{2j}
                                      \longrightarrow L .
$$

固定表上漂移光滑有界，空间导数有界，连续时间方程是该创新过程，所以 Euler 末值依分布收敛。标准高斯对数 Sobolev 不等式经复合，先对有界光滑函数取极限，得到

$$
        \operatorname{Ent}(u^2)\le2L E\|\nabla u\|^2
                           \qquad\text{在 }Z\text{ 的分布下}.         \tag{3}
$$

## 条件梯度

在末次报告下，第一层的任一单位实方向 $a\cdot X$ 在本身均值周围有方差代理 $M_X$ 的次高斯界。对数矩母函数的二阶导数是再倾斜后的协方差，取绝对值窗后以零场二点控制即可。于是对 $F>0$ 和 $m=T_X F$，

$$
       \frac{\|\nabla m\|^2}{m}
          \le 2t M_X\big(E[F\log F\mid Z]-m\log m\big).            \tag{4}
$$

事实上 $\nabla m=\sqrt t\operatorname{Cov}(F,X\mid Z)$。在固定报告下用密度 $F/m$ 改变第一层条件概率，熵变分界给每一单位方向的均值位移至多为 $\sqrt{2M_X E[(F/m)\log(F/m)\mid Z]}$。取沿位移的方向即得 (4)。把 (3) 作用于 $\sqrt m$，得

$$
       \operatorname{Ent}(m)\le c_X
              (\operatorname{Ent}(F)-\operatorname{Ent}(m)).
$$

这证明 (2) 第一行。条件独立给 $\operatorname{Cov}(F,G)=\operatorname{Cov}(T_X F,T_Y G)$，故第二行及 Cauchy 给第三行。

## 双向概率界

对两层各自的事件 $A,B$，令 $\rho=\min(\rho_X,\rho_Y)$。有

$$
  \boxed{\qquad
    [P_X(A)P_Y(B)]^{1/(1-\rho)}
        \le P(A\cap B)\le [P_X(A)P_Y(B)]^{1/(1+\rho)} .
   \qquad}                                                         \tag{5}
$$

只证 $\rho=\rho_X$。对正函数 $F$，实数 $p>0$，取 $q=p+(p-1)/c_X$。写 $\|f\|_u=(E f^u)^{1/u}$，$u=0$ 时取几何均值。则有

$$
    \|T_X F\|_q\le\|F\|_p\quad(p>1),\qquad
    \|T_X F\|_q\ge\|F\|_p\quad(0<p<1).                             \tag{6}
$$

为证，把 $s$ 从 $\min(p,1)$ 变到 $\max(p,1)$，令 $v_s=(T_X F^s)^{1/s}$，$r=p+(p-s)/c_X$。当 $r\ne0$ 时，

$$
  \frac d{ds}\log\|v_s\|_r
   =\frac{-\operatorname{Ent}(v_s^r)}{c_X r^2 E v_s^r}
      +\frac{E[v_s^r H_s]}{s^2 E v_s^r},\qquad
 H_s=\frac{E[F^s\log F^s\mid Z]}{T_X F^s}-\log T_X F^s .
$$

由 (3) 作用于 $v_s^{r/2}$、(4) 作用于 $F^s$，右端非负。有限表下 $F>0$ 有正下界，$r=0$ 由连续性补齐。因此 (6) 成立。取 $p=1\pm\rho_X$，恰有 $q=p/(p-1)$。给正函数 $F,G$，在 $E[T_X F\cdot T_Y G]$ 用正向或反向 Hölder，再对 $T_Y$ 用条件 Jensen，得 (5) 对应的正函数不等式。令正函数趋于事件指示即可。

## 原格适用范围

在[局部磁化稿 (1)](patch.md)的物理接触下，采用共同细化格胞的归一指标，各坐标含测度质量的平方根。$M_X,M_Y$ 由单层行和有统一上盖，$M$ 亦然，故固定 $t>0$，(2)、(5) 中的严格常数一致于两张格的倍率与任意实背景。也适用于固定平面上有限面积接触。这里没有用平面二点平方积分。特别地，(5) 是对整层任意事件的估计，不要求读数连续或单调。

在三维体盒中，与[交换稿 (2)](swap.md)的双向密度估计都可用。平面上的 (5) 并不声称联合律有同样的双向密度。若接触强度 $t$ 增大，本页的 (1) 仍允许误差常数按 $\exp(C t^{d/(d-2b)})$ 的量级退化。
