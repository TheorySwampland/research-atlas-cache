# 多维法向上的四次形判据

本页给[二维四点判据](exclude.md)的一个推广。假设所有实际切线各自有尺度律。取一条 $X_0$，在其相对邻域内 $m=\dim M_X$ 为常数且 $C_X=0$。用[四点球有限部分](exclude.md)的对称形式 $D_0=D_{X_0}$，记 $K$ 为第一槽核，$N=K^\perp$。定义
$$
      \langle z,A(y)\rangle=D_0(z,y,y,y),\qquad y,z\in N .
$$
在[三次外圈](shell.md)及其候选输入下，若
$$
              \dim K=1,\qquad A(y)\ne0\quad(0\ne y\in N),          \tag{1}
$$
则 Comparator C 成立。$\dim K=0$ 时，只用[四点割线](../spectrum/four.md)就够。若 $\dim K>1$，再要求[多维法向稿](../drift/normal/cubic.md)中的内部图条件，第一项改用此条件也可以。这里的 $K$ 取**四点型的核**。本页并不由 $C_{X_0}=0$ 单独推断整邻域的三点型消失。

## 图及速度

反设 C 失败。按[四点速度稿 (1)](../drift/normal/four.md)，在 $X_0$ 的任意两列不同切线上，归一割线沿子列给 $K$ 中非零方向。该证明只用两边三点表恒零及共同重数。取固定的分离磁坐标向量 $(F,G)$，使线性化 $T_{X_0}$ 为 $K\oplus N$ 的正交坐标。同[多维法向稿](../drift/normal/cubic.md)，在任意小的适当邻域内有 $G=g(F)$，斜率上盖随邻域缩小趋零。若 $\dim K=1$，内部图由连通性；其它情况按假设。$N=0$ 时匹配所有坐标，按[一维稿](../drift/secant/phase.md)的慢峰与非零割线矛盾。

取内部点和小球，在停留区间 $I$ 中令 $r(t)=G(\mu(t))-g(F(\mu(t)))\in N$，$e_I(t)=t^{-3}+(1+\operatorname{dist}(t,I^c))^{-4}$。按[四点速度 (2)–(4)](../drift/normal/four.md)有
$$
       H(t)\le C\big(|r(t)|^3+e_I(t)\big).
$$
确实，平峰取 $\epsilon_i=H(t_i)$，若非零割线被 $F$ 消去，$T_X$ 可逆给 $|r(t_i)|\asymp d_i$，这里使用向量范数即可。$O(d_i^3)$ 上盖传到一般时刻只用范数三角不等式。所有向量版常数可沿缩小的图统一，起始时间可对每张图另取。后面在任意晚满足 $|r(t_i)|^3\ge e_{I_i}(t_i)$ 的时刻，取 $\epsilon_i=|r(t_i)|^3$ 可用[相邻原格窗口](../drift/normal/window.md)，且 $d_i\asymp|r(t_i)|$。

## 只在共同极限点计算四次形

将图缩向 $X_0$，在每张图选上述时刻趋于无穷，取子列使 $r(t_i)/|r(t_i)|\to y$。此时 $v_i/|r(t_i)|\to T_{X_0}^{-1}(0,y)$，后者在给定正交坐标中就是 $y$。原格一步的单元增量为 $O(|r(t_i)|^3)$，由相邻原格稿 (4)；因此可用[局部三次比较](local.md)。由[三次外圈 (1)](shell.md)和相邻原格稿 (2)、(5)，记 $\delta_l$ 表 $l=\log 2$ 的一步变化，有
$$
        \frac{(\delta_l F,\delta_l G)}{|r(t_i)|^3}
                    \longrightarrow \frac{2\pi l}{3}\,(0,A(y)).
$$
四次形有 $K$ 核给第一分量为零。故 $\delta_l r/|r(t_i)|^3$ 的极限为 $(2\pi l/3) A(y)$。这里无需比较变动模型之间有限部分积分的导数。

置 $V(0)=0$，$V(z)=D_0(z,z,z,z)/|z|^3$。这是 Lipschitz 函数，离开零的二阶导数至多 $C/|z|$。对单位 $y$，
$$
            \nabla V(y)\cdot A(y)
                 =4|A(y)|^2-3\langle y,A(y)\rangle^2
                 \ge |A(y)|^2\ge\min_{|z|=1}|A(z)|^2>0 .
$$
一步 Taylor 余项为 $O(|r(t_i)|^5)$，故 $\delta_l V(r(t_i))\ge c|r(t_i)|^3$。如果每张充分小图都在任意晚仍有违反该式的时刻，取上述对角列即矛盾。因此可在一张固定图上对全部充分晚时刻使用，前提 $t,t+l\in I$ 且 $|r(t)|^3\ge e_I(t)$。其余时刻按 $H$ 的上盖及 $\log H$ 的 Lipschitz 界直接控制一步损失。于是
$$
                  V(r(t+l))-V(r(t))\ge c'H(t)-C e_I(t).
$$
从趋近内部点到首次离开小球积分，按[二维消漂末节](../drift/normal/sign.md)得矛盾。这一推广仍不能处理法向上有非零临界点的四次形。
