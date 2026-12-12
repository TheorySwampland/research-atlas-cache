# 多个法向坐标的单调函数

沿用[二维定号](sign.md)的共同假设，包括[一步二次变化 (Q)](../../beta/step.md)、[三点共振](../../spectrum/resonance.md)和全部实际切线的尺度律。本页把维数二的判据推广到任意维数。设在一条切线 $X_0$ 附近 $m=\dim M_X$ 为常数。置
$$
   K_0=\{v\in M_{X_0}: C_{X_0}(v,\,\cdot\,,\,\cdot\,)=0\},
     \qquad N=K_0^\perp,\qquad k=\dim K_0 .
$$
在 $N$ 上定义对称双线性映射 $B$，
$$
          \langle w,B(y,z)\rangle=C_{X_0}(w,y,z)\qquad(w\in N).
$$
若
$$
                  k=1,\qquad B(y,y)\ne0\quad(0\ne y\in N),          \tag{1}
$$
则 Comparator C 成立。这里并不需要某个固定坐标读出 $B(y,y)$ 的同号分量。例如平面上的三次型 $x^3-3xy^2$ 给出 $B((x,y),(x,y))=(x^2-y^2,-2xy)$，有 (1) 的无零性质，方向可以覆盖单位圆。

$k=0$ 时由共振直接得到 C。若 $k>1$，将 (1) 中的 $k=1$ 替换成下文的**内部图条件**也可。$N=0$ 时只需内部图条件，一维已在[一维消漂](../secant/phase.md)处理。

## 内部图条件

用[单射](../../variation/injective.md)取 $k$ 个读数 $F$ 和 $m-k$ 个读数 $G$。均为分离磁矩的有限线性组合，使
$$
             T_{X_0}v=\big(L_{X_0}(v;F),L_{X_0}(v;G)\big)
                               =(\Pi_{K_0}v,\Pi_N v).
$$
以下坐标空间分别识别为 $K_0,N$，定义 $T_X$ 时保留同一组读数。由[无穷远稿](charge.md)及[相位稿](../secant/phase.md)首节，$T_X$ 及径向内积、三点型在 $X\to X_0$ 时按移动正交基的配对收敛，特别 $T_X$ 一致可逆。

[非零割线](../secant/curve.md)与共振给出，任意两条不同的切线共趋 $X_0$ 时，归一割线必沿子列趋于某个 $0\ne v\in K_0$ 的 $T_{X_0}v$。因此任给 $\eta>0$，邻域取得足够小，$F$ 在邻域内的切线集上单射，且该处
$$
             G=g(F),\qquad |g(a)-g(b)|\le\eta |a-b| .
$$
内部图条件是 $X_0$ 的任一充分小闭邻域内，切线的 $F$ 像具有非空内部，内部按 $K_0$ 计。$k=1$ 时，若 C 不成立，此条件由[相位稿](../secant/phase.md)的连通性论证自动满足。取内部像点时须使其原像也在邻域内部。可先把邻域再缩小一次，再在原先的图上使用该点。

反设 C 不成立。由上述条件如[二维定号](sign.md)取得 $X_*$ 及一枚小球 $U$，使所有充分晚进入 $\overline U$ 的格站归一场 $\mu(t)$ 均能由图内唯一切线 $Q(t)$ 匹配 $F$，且两者距离趋零。仍写
$$
                   r(t)=G(\mu(t))-g(F(\mu(t)))\in N .
$$
于是 $r(t)\to0$，且二维稿 (2) 的增量控制原样成立。若 $N=0$，按[相位稿 (1)](../secant/phase.md)选平峰，用[相邻原格稿 (6)](window.md)得到非零 $v$ 却有 $T_X v=0$，矛盾。以下设 $N\ne0$。

## 固定坐标中的三次型

在 $M_X$ 上用实际径向内积把三点型最后两腿收缩成向量，记为 $B_X$。对 $y\in N$ 置
$$
   R_X(y)=T_X B_X\big(T_X^{-1}(0,y),T_X^{-1}(0,y)\big)
                              \in K_0\oplus N.
$$
由移动基收敛及定义，缩小邻域后对所有 $X$ 有
$$
              |R_X(y)-(0,B(y,y))|\le\eta |y|^2 .                    \tag{2}
$$
不要求 $K_X$ 恰好有 $k$ 维。由 (1) 可置 $\sigma=\min_{|z|=1}|B(z,z)|>0$。在 $N$ 上取
$$
       V(y)=\frac{\langle y,B(y,y)\rangle}{|y|^2}\quad(y\ne0),
                            \qquad V(0)=0.
$$
$V$ 为一次齐次 Lipschitz 函数，离开零点后光滑且 $\|\nabla^2 V(y)\|\le C/|y|$。因三条腿对称，
$$
 \begin{aligned}
   \langle\nabla V(y),B(y,y)\rangle
          &=3\frac{|B(y,y)|^2}{|y|^2}
                -2\frac{\langle y,B(y,y)\rangle^2}{|y|^4}\\
          &\ge \frac{|B(y,y)|^2}{|y|^2}\ge\sigma^2 |y|^2 .           \tag{3}
 \end{aligned}
$$
故可预先选取 $\eta$，使 $\eta<\sigma/2$ 且 $(\eta+\eta^2)\sup|\nabla V|\le \sigma^2/2$。

## 法向距离与速度

取[二维稿 (3)](sign.md)的平峰，用 $\epsilon_i=H(t_i)$ 及匹配的 $Q_i$。记 $d_i,v,u,X$ 如[相邻原格稿](window.md)。则 $u,v\ne0$，$\epsilon_i=o(d_i)$，且
$$
        T_X v=(0,y),\qquad r(t_i)/d_i\to y\ne0 .
$$
由 (2)，$B_X(v,v)\ne0$。两次除法比较相邻原格稿 (5) 与 (Q)，得 $\epsilon_i\asymp d_i^2\asymp |r(t_i)|^2$。因此二维稿沿 $H$ 逐次加倍走到平峰或端点的证明仍给出
$$
                H(t)\le C\big(|r(t)|^2+e_I(t)\big),\qquad
             e_I(t)=t^{-3}+(1+\operatorname{dist}(t,I^c))^{-4}       \tag{4}
$$
适用于在 $U$ 的任一充分晚停留区间 $I$。该证明只用范数的三角不等式。

取 $t_i,t_i+l\in I_i$，$\epsilon_i=|r(t_i)|^2\ge e_{I_i}(t_i)$。如二维稿，在半径 $4\epsilon_i^{-1/8}$ 的窗内 (4) 及 $r$ 的增量控制给 $H\le C\epsilon_i$。用 $G$ 的割线界得 $\sqrt{\epsilon_i}\le C d_i$。再次有 $\epsilon_i=o(d_i)$，$T_X v=(0,y)$，$r(t_i)/d_i\to y\ne0$。故
$$
              z=\lim_i\frac{r(t_i)}{|r(t_i)|}=\frac{y}{|y|},
                    \qquad \frac{d_i^2}{\epsilon_i}\to|y|^{-2}.
$$
按相邻原格稿 (5)、(2) 和 (Q)，记 $\delta_l$ 为 $t_i$ 到 $t_i+l$ 的增量，
$$
          \frac{(\delta_l F,\delta_l G)}{\epsilon_i}
                       \longrightarrow l T_X u=2\pi l R_X(z).
$$
$g$ 的增量以 $\eta|\delta_l F|$ 控制。故
$$
     \limsup_i\left|\frac{\delta_l r}{2\pi l\epsilon_i}-B(z,z)\right|
                                                        \le\eta+\eta^2.
$$
由 $\delta_l r=O(\epsilon_i)$，沿此增量的 Taylor 余项为 $O(\epsilon_i^{3/2})$。式 (3) 给
$$
      \liminf_i\frac{V(r(t_i+l))-V(r(t_i))}{2\pi l\epsilon_i}
                                                  \ge\sigma^2/2 .
$$
任意这样的序列都可抽到上述子列，因此有统一正下界。若 (Q) 的非零前因子为负，用 $-V$。

其余时刻 $|r(t)|^2<e_I(t)$，用 $V$ 的 Lipschitz 性与 (4)、$\log H$ 的 Lipschitz 界控制负向增量。合并即得
$$
       V(r(t+l))-V(r(t))\ge cH(t)-C e_I(t)\qquad(t,t+l\in I).
$$
沿从 $X_*$ 趋近列到首次出口的区间积分，如[二维稿末节](sign.md)排除出口，证明 C。

## 判据留下的可能

若 C 失败，在每一处 $m$ 局部最小且 $k=1$ 的切线上，除一维已排除外，必有
$$
   v\notin K_0,\qquad C_{X_0}(\,\cdot\,,v,v)=0 .
$$
此时三次型在去掉 $K_0$ 后仍有非零奇点。若 $k>1$，仅凭切线集连通性尚不能保证内部图条件。即使 $k=1$，若 (1) 的无零性质失效，(4) 的上盖仍可从平峰处的 $H\lesssim |r|^2$ 得出，但同阶的单调增量不再由 (Q) 给出。
