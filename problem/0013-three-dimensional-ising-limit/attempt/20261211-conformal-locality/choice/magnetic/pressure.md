# 平面展开时的压强降幅除以强度平方完全单调

采用[逐边公式](planar.md)与[反号根删除](delete.md)输入。取任意非负有界紧支平面源 $f$。以 $v$ 表非负的磁源强度平方，对相异平面点 $z,w$ 记

$$
       K_{v,f}(z,w)=
          \lim_{h,l\downarrow0}
             \frac{E_{\sqrt v f}[\mathsf T_{z,h}\mathsf T_{w,l}]}{hl},
       \qquad
       \mathsf T_{z,h}=\tfrac12[X(z+hn)-X(z-hn)] .
$$

这只指位于两个正距点的分离插入。倾斜仅用平面源 $f$。有

$$
       \frac{K_0(z,w)}{E e^{\sqrt v X(f)}}\le K_{v,f}(z,w)
                      \le K_0(z,w)=-S_2'(|z-w|)/|z-w| .
                                                                    \tag{1}
$$

左侧在分子指数展开中仅取零次项，各个偶次项由[逐边稿 (3)](planar.md)非负。右侧用同一式的上盖。实际上有绝对收敛展开

$$
   K_{v,f}(z,w)=
     \frac{\displaystyle\sum_{j\ge0}
          \frac{v^j}{(2j)!}D_{12} S_{2j+2}(z,w,f,\ldots,f)}
          {\displaystyle E e^{\sqrt v X(f)}} .
$$

其中面标的碰撞按逐边稿 (5) 的传递步骤去掉，$f$ 的支撑可含 $z,w$，因为该稿 (3) 的包络在两条法向腿之外只含面标彼此的二点。每个 $K_{v,f}(z,w)$ 关于 $v>0$ 完全单调。确实，[单流删除](delete.md)给出有限图上全部阶有限差分的符号，先按原格自由耗尽，再取网格及高度极限，符号仍保留。解析性由上式分子分母的局部一致收敛，故可用差分读取导数符号。

令非负面源按光滑流 $T_t$ 推前为 $f_t$，$t$ 在紧区间，假设支撑邻域内流双 Lipschitz 常数和速度场 Lipschitz 常数一致，且所有距离非减。记速度为 $V_t$，从[逐边公式 (2)](planar.md)有

$$
 \boxed{\quad
   -\frac1v\frac d{dt}P_X(\sqrt v f_t)
       =\frac12\iint f_t(z) f_t(w)\,
         [V_t(z)-V_t(w)]\cdot(z-w)\,K_{v,f_t}(z,w)\,dz\,dw .
       \quad}                                                       \tag{2}
$$

事实上先微分矩母函数，第 $2j+2$ 阶的两枚法向腿有 $\binom{2j+2}2$ 种选择，留下 $(2j)!$ 分母和系数 $1/2$。再除以矩母函数如上。速度差及位移相乘至多 $C|z-w|^2$，故 (1) 在这个积分中仅需可积二点。按 (4) 型 Wick 上盖可将各阶绝对误差求和。对有界密度也可先把所有移动移到初始坐标上微分。

右端权均非负，故除去 $v$ 的瞬时降幅及任意两时刻之间的总降幅均对 $v$ 完全单调。特别令 $f_\lambda(z)=\lambda^{-2}f(z/\lambda)$，$V(\lambda)=E X(f_\lambda)^2$。对 $\lambda\ge1$，有

$$
  \frac{V(1)-V(\lambda)}{2 E e^{\sqrt v X(f)}}
    \ \le\ \frac{P_X(\sqrt v f)-P_X(\sqrt v f_\lambda)}{v}
    \ \le\ \frac{V(1)-V(\lambda)}2 .                               \tag{3}
$$

首式用 $P_X(\sqrt v f_t)$ 沿流非增。取极限 $v\to0$ 给右端等号。这里的完全单调性是对已经除以 $v$ 的差，不将乘回后的差直接称为 Bernstein 函数。
