# 速度方向与偏差方向的混合零值

假设及符号同[相邻速度](acceleration.md)。
令 $t_i\to\infty$，$\mu(t_i),Z_i\to X$，$Z_i$ 可为任意实际切线。
写 $y_i=p(t_i)-F(Z_i)$、$r_i=|y_i|$。
取满足以下条件的时刻列
$$
   \frac{t_i r_i}{1+|\log r_i|}\longrightarrow\infty,\qquad
   \frac{r_i^8+t_i^{-3}}{H(t_i)}\longrightarrow0 .                  \tag{1}
$$
对任意同时取得的方向极限
$$
       \frac{y_i}{r_i}\to \xi,\qquad
       \frac{p(t_i+\tau)-p(t_i)}{|p(t_i+\tau)-p(t_i)|}\to\eta
$$
有
$$
 \boxed{\displaystyle
         \mathcal C_X(\xi,\xi)=0,\qquad
         \mathcal C_X(\xi,\eta)=0 .}                                \tag{2}
$$
第一项来自[所有非抛物尺度的二次零值](cone.md)。
后一项使用两份原格的混合二次式，约束三点型已经有奇点时的运动。
速度读数的分母由[相邻速度 (5)](acceleration.md)最终非零。
(1) 例如容许 $H(t_i)\asymp r_i^3$ 且 $t_i r_i/(1+|\log r_i|)\to\infty$。
没有假定速度的三次律。

## 固定偏差方向上的对称矩阵

令 $L z=2\kappa\mathcal C_X(\xi,z)$，它在 $M_X$ 中自伴。
反设 $L\eta\ne0$。
选 $\sigma=\pm1$ 使 $\langle\eta,\sigma L\eta\rangle\ge0$，记 $D=\sigma L$。
在第 $i$ 列中始终固定 $Z=Z_i$，简写
$$
  t_n=t_i+\sigma n\tau,\qquad
  W_n=W_Z(t_n),\qquad y_n=p(t_n)-F(Z),\qquad r=r_i .
$$
由相邻速度 (5)，$W_0$ 的方向也趋于 $\eta$，其模长可比 $H(t_i)$。

先给出可在下文使用的统一口径。
取固定 $A>0$，只看
$$
      0\le n\le A(1+|\log r|)/r .
$$
所有时刻均大于 $t_i/2$。
当一段上 $|y_n|\le2r$，且该段从初始点开始、到当前为止从未越界，场律一致趋于 $X$。
事实上只要场没有先离开[速度上盖](weight.md)邻域，一步任意固定磁矩差至多 $C_f r^2$，相加得 $O_f(r(1+|\log r|))=o(1)$，排除先离开。
若另有 $|y_n|\ge r/2$，由圆锥稿 (1) 得 $H(t_n)=o(r^2)$，此处对该段每个这样的位置一致成立。
若在所用点还满足 $H(t_n)\ge cH(t_i)$，则 [相邻速度 (5)](acceleration.md) 统一给
$$
 \begin{aligned}
      |W_n|&\asymp H(t_n),\qquad |y_{n+1}-y_n|\le C|W_n|,\\
      W_{n+1}&=W_n+r D W_n+\mathcal R_n,\qquad
      |\mathcal R_n|\le
             \big(C|y_n/r-\xi|+o(1)\big) r |W_n| .                  \tag{3}
 \end{aligned}
$$
第一行负向位移用 $\log H$ 的 Lipschitz 性及实际速度上盖。
高度条件 $H(t_n)\ge cH(t_i)$ 只用于保证相邻速度稿的两项比值趋于零，故只要沿所用列仍有
$(r^8+t_i^{-3})/H(t_n)\to0$，同一 (3) 也成立。
其常数由局部上盖及反例列抽取给出，不随预先固定的 $c$ 变化。
在首次跌破某个固定 $c$ 时，因 $H(t_{n+1})\ge e^{-\rho\tau}H(t_n)$，(3) 的可比性也能用于这一步的终点。

## 在有限个缩放时间内取得正方向

取函数 $q(u)=\langle u,D u\rangle$，$|u|=1$。
对曲线 $u(s)=e^{sD}\eta/|e^{sD}\eta|$，
$$
     \frac{d}{ds}q(u(s))=2\big(|Du(s)|^2-q(u(s))^2\big)\ge0 .
$$
起点若为零，则导数严格为正。
因此可选固定 $s_*\ge0$ 使 $q(u(s_*))>0$。
到 $n_0=\lfloor s_*/r\rfloor$，有
$$
       W_n/|W_0|=e^{nrD}\eta+o(1),\qquad y_n/r=\xi+o(1)
                           \quad(0\le n\le n_0) .                  \tag{4}
$$
证明时先限制 $|y_n/r-\xi|\le1/4$ 和 $H(t_n)\ge c H(t_i)$。
由前节的 $o(r^2)$ 速度界，$O(1/r)$ 步内坐标总变化为 $o(r)$，第一个限制不会先失效。
于是 (3) 是线性方程的步长 $r$ 近似，离散 Grönwall 给 (4)。
有限时间内 $|e^{sD}\eta|$ 有正下界。
预先取 $c$ 足够小，由 (3) 在首次跌破处的可比性，第二项限制也不会失效。
特别 $|W_{n_0}|\ge c' H(t_i)$。

## 线性角向边界和放大

在 $0$ 与 $q(u(s_*))$ 之间选 $\beta$，避开 $D$ 的有限个本征值。
则在 $|q(u)-\beta|\le\epsilon_0$ 的一条固定薄层内，$|Du|^2-q(u)^2$ 有正下界。
若该层为空，跨越它的一步同样可禁止。
沿 $U_n=W_n/|W_n|$，(3) 给
$$
 \begin{aligned}
   \frac{|W_{n+1}|}{|W_n|}&=1+r q(U_n)+O(r\delta_n),\\
   q(U_{n+1})-q(U_n)&=2r\big(|DU_n|^2-q(U_n)^2\big)+O(r\delta_n),\\
   \delta_n&=|y_n/r-\xi|+r+o(1).
 \end{aligned}                                                       \tag{5}
$$
取 $\gamma>0$ 固定充分小，只要 $|y_n/r-\xi|\le\gamma$，从 $n_0$ 的方向出发即保持 $q(U_n)\ge\beta$，且
$$
                       |W_{n+1}|\ge(1+\beta r/2)|W_n| .
$$
在相应的停止前，高度仍有 $H(t_n)\ge cH(t_i)$。
同上，初值下界及 $W_n$ 的增长和首次跌破时的可比性排除失效。

实际坐标不能先离开上述 $\gamma$ 邻域。
确实直到首次离开的一步，用等比增长反向求和，
$$
     \sum_{k=n_0}^{n}|y_{k+1}-y_k|
          \le C\sum_{k=n_0}^{n}|W_k|\le C'\frac{|W_n|}{r}=o(r).
$$
最后一步用所处区域内 $|W_n|\le C H(t_n)=o(r^2)$，以及 (4) 的初值位置。
所以 (5) 一直成立到给定时限。
由 $H(t_i)/r^8\to\infty$，取充分大的固定 $A$，在 $A(1+|\log r|)/r$ 步以内必有 $|W_n|> r^2$。
与统一的 $o(r^2)$ 矛盾，证明 (2)。

## 留下的自由度

若核 $\ker\mathcal C_X(\xi,\cdot)$ 大于 $\mathbb R\xi$，(2) 仍容许沿该核运动。
特别整张三点型的公共核自动包含在内。
本页先用 $r^8=o(H)$，另见[可替换为任意固定幂](power.md)的参数核对。
