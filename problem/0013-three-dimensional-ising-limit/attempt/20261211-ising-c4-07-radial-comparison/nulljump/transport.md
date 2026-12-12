# 无伸缩律时的两行与微分式

Lacia，ising-c4-07。沿用[尺度窗 (1)–(7)](scale.md)的候选前提和记号，允许在单次配对中把 $\omega$ 换成 $\omega^{(n)}$，上盖仍用正权。用[两行稿](row.md)中的
$$
   s=x+z,\quad r=x-z,\quad
       E_y(x,z),\ C_y(x,z),\ L_y(x,z),\quad
       G=G(\sin(yv)),\quad H_y ,
$$
这里 $v$ 为横向位置。$x,z,y>0$。令 $l=s+y$。本页各上盖在对角 $x=z$ 处也成立。

## 所需的量化

令 $m=\min(x,z)$。存在 $h(s,y),k(s,y)$，当 $s,y$ 在任意固定正紧段时，满足
$$
 \boxed{\begin{aligned}
      \frac{4E_y(x,z)}{y^2}
                &=\frac{2\pi_{\rm c} D(l)xz}{s l^2}
                            +xz\,h(s,y)+O(\mathfrak e_m),\\
      \frac{4xz L_y(x,z)}{y^2}
                &= xz\,r\, k(s,y)+O(\mathfrak e_m),\\
      \mathfrak e_m&=m j(1)+\sqrt m\,\eta(m) .
 \end{aligned}}                                                     \tag{1}
$$
另有
$$
       \boxed{\quad
        8y^2 k_s=(y\partial_y^2-2\partial_y-y\partial_s^2)
                                (y^2 h)+O_{\mathcal D'}(j(1)).
               \quad}                                               \tag{2}
$$
末项表示在内紧片上以有限阶测试半范数乘 $C j(1)$ 控制的分布。次数为 $-3$ 的规律在这里换成**平移权重**。令 $\omega_u(t)=\omega(t+u)$，则
$$
        l^3 h_{\omega}\big(l(1-t),lt\big)
                     =h_{\omega_{\log l}}(1-t,t)\qquad(0<t<1) ,
                                                                     \tag{3}
$$
$k$ 同样。各上盖对平移后的权同样成立，(1) 中的 $j(1),\eta(m)$ 改成 $j(l),\eta(lm)$，若平移量为 $\log l$。符号 $l$ 在 (3) 表共同的放大比。

## 对易的剖面直接用割线

对实偶乘子 $F_y$，只取 $I,G(\cos(yv)),H_y$ 三者。令
$$
       P_F(x,z;y)=\langle w_x,F_y w_z\rangle,\qquad
             P_{F,d}(s,y)=P_F(s/2,s/2;y).
$$
这些实对称配对满足
$$
     4\partial_s\partial_r P_F
        =-\langle\Delta_x,F_y w_z\rangle
                          +\langle F_y w_x,\Delta_z\rangle .
$$
使用 $w_p''=\kappa w_p-\Delta_p$ 和真长度与读数对易即可。$H_y$ 至多 $4y\kappa$，各项可在有限长度带后解除，乘长度幂的参数导数由正弦支撑给出。由[尺度窗 (4)](scale.md#正弦波与-stieltjes-量)，当 $s,y$ 在正紧段，右侧绝对值至多
$$
                   C\big(\eta(m)m^{-5/2}+j(1)m^{-5/2}\big).
$$
对 $H_y$ 还可将第二项中的 $j(1)$ 换为 $\eta(1)$。直接使用这一估计积分会使第二项多出 $m^{-1/2}$。为 (1) 的第一行，对有界 $F_y$ 另有较强的
$$
                  C\big(\eta(m)m^{-5/2}+\eta(1)m^{-1/2}\big)
$$
因为固定 $s$ 内段至少一端离零。$s\to\infty$ 且 $|r|\le s/2$ 时，三者的右侧都至多 $C s^{-3+\beta}\eta(1)$。对 $[s,\infty)\times[0,r]$ 定向积分得到
$$
   \begin{aligned}
        P_F-P_{F,d}&=O\big(\eta(1)+\eta(m)m^{-1/2}\big)
                                  &&(F_y=I,G(\cos(yv))),\\
        P_H-P_{H,d}&=O\big(j(1)m^{-1/2}+\eta(m)m^{-1/2}\big).
   \end{aligned}                                                       \tag{4}
$$
$P_H$ 表 $F_y=H_y$ 的情形。积分时关于小端 $v'$ 的一维费用由
$$
   \int_m^C v'^{-3/2}\eta(v')\,dv'
             \le C'\eta(m)m^{-1/2}
$$
控制，因[尺度窗 (2)](scale.md#读数)中 $\beta<1/2$。具体在二重积分中固定 $v'=(s'-|r'|)/2$，剩余一维长度至多 $2v'$。远端给出的 $\eta(1)$ 在第二行已吸收。

置
$$
 \begin{aligned}
   T_0&=P_{I,d}-P_{\cos,d},\qquad R=P_{H,d},\\
   h(s,y)&=\frac4{y^2}\left(T_0(s,y)-
                   \frac{\pi_{\rm c}D(l)y^2}{2s(s+y)^2}\right),\\
   k(s,y)&=-\frac1{2y^2}\int_s^\infty R(t,y)\,dt .
 \end{aligned}                                                       \tag{5}
$$
有 $|R(t,y)|\le C y/t^3$。由 $E_y/(xz)=P_I-P_{\cos}$ 及 (4)，即得 (1) 首式。按[逐切线换元 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)，$w_{lp}$ 换单位后有 $l^{-1/2}$ 的因子，$H_{ly}$ 多带 $l^{-1}$，而 $D(l)=D_{\omega_{\log l}}(1)$。这证明 (3) 以及 $k$ 的对应式。无需跨切线共同角向量。

## 混合式的小端

按[两行稿 (5)–(7)](row.md#混合式直接在指数波上读)保留两次移槽。图域及撤截断沿用[逐切线稿末节](fiber.md#复旋转与混合式的可用范围)所列逐条输入。这里的固定正弦 $\sin(yv)$ 也允许直接使用。具体由[单条完整换轴 (2)](../../20261211-ising-c4-02-entropy/balance/vector.md)及[普通参数导数 (4)](../wave/regular.md#绕开真实应力余项求导)，在此直积分上有
$$
       \|D_p^{-1}JG w_p\|
          \le C p^{-1/2}\big(y/p+(y/p)^2\big).
$$
两行稿的同一估计只要求剪切质量密度与长度尾的上盖，换任意尺度时轨道权依旧有此上盖。对 $p$ 很小且 $y$ 在正紧段，有额外的
$$
            \boxed{\quad \|D_1^{-1}JG w_p\|\le C p^{-3/2}
                                      \qquad (0<p<1) .\quad}        \tag{6}
$$
直接在 $q=\pm y$ 对 $\nu(q)Z_{\pm p}$ 的完整换轴式求 $q$ 导数。当 $p$ 小于 $y/2$，$q\pm p$ 离零；$|S|>2$ 上无真实项。依[两行稿 (5)](row.md#奇行近似与转动)的移相导数估计，只需
$$
   \begin{gathered}
        \|D_1\nu(q)Z_{\pm p}\|\le C,\qquad
        \|D_1\partial_q\nu(q)Z_{\pm p}\|\le C p^{-1/2},\\
        \|D_1\nu(\pm p)\partial_q Z_q\|\le C p^2.
   \end{gathered}
$$
前一式用调和界的导数方差至多 $C\min(1,\kappa)$，普通范数用 $\nu(q)Z$ 与 $v_{\pm p}$；第二式扣去位置导数在原点的值后至多 $C|v|$，用 $\|\Lambda Z_{\pm p}\|\le C p^{-1/2}$。第三式普通部分用 $\|\kappa\partial_q Z_q\|$，质量部分用同一调和导数界：剖面 $\nu(\pm p)$ 的导数方差至多 $C p^4\kappa$，带有 $\nu(\pm p)$ 的 $\partial_q Z_q$ 和 $Z_q$ 普通范数均为 $O(p^2)$。所以移相给 $D_1^{-1}J$ 作用在 $\nu(q)Z_{\pm p}$ 后的范数至多 $C p^{-1/2}$，较低自旋用 $|J|\le2M$ 即足。作两符号差并除以 $2p$ 得 (6)。

因此对 $m=\min(x,z)$ 且 $s,y$ 在正紧段，[两行稿 (6)](row.md#混合式直接在指数波上读)中把 $\kappa w_p$ 换成 $w_p''$ 的全部误差至多
$$
   C\left[
        \eta(m)m^{-5/2}+
                    \big(j(m)+j(1)\big)m^{-3/2}\right].
$$
小端为 $\Delta_m$ 时直接用[尺度窗 (4)](scale.md#正弦波与-stieltjes-量)的普通及质量权，另端的 $D_1^{-1}JG w_p$ 有界。小端为 $JG w_m$ 时用 (6)，普通的 $GJ w_m$ 有一致上盖。若 $s\ge1,|r|\le s/2$，远端同两行稿，用[尺度窗 (2)](scale.md#读数)多付 $s^\beta$，至多 $C s^{-2+\beta}j(1)$。右端 $P_H$ 到 $R$ 用 (4)，在远端同理为 $O(s^{-3+\beta}j(1))$，可在 (4) 的积分中对 $H_y$ 多付 $s^{-2}$ 得到。于是
$$
     8\partial_s\partial_r L_y=R+
                O\left(\eta(m)m^{-5/2}
                      +(j(m)+j(1))m^{-3/2}\right)
$$
在有界段成立，且有上述远端上盖。再对 $[s,\infty)\times[0,r]$ 积分，$m^{-3/2}$ 项只需 $\int_0^1 j(v')v'^{-1/2}dv'\le C j(1)$，同样因 $\beta<1/2$。故
$$
                L_y=y^2 r k(s,y)/4+
                          O\big(j(1)+\eta(m)m^{-1/2}\big).
$$
这给 (1) 末式，较 (4) 直接用全图上盖保留了小动量处的普通量。

## 微分式只在正内段使用

在任一 $s,y$ 内紧片，另取一枚固定小支撑的 $r$ 光滑平均窗使 $x,z$ 一致离零。按 $H_y$ 的定义，
$$
         P_H=(-y\partial_y^2+2\partial_y+y\partial_z^2)P_{\cos}
                                      +O(\eta(1)).
$$
最后一项来自 $\kappa w_z-w_z''$，使用[尺度窗 (4)](scale.md#正弦波与-stieltjes-量)的普通范数。两侧按本页 (4) 换成只依赖 $s,y$ 的对角值，右侧的两阶微分只在分布中读。即先向测试乘所选的 $r$ 窗，再把微分移给测试。于是 $\partial_z^2$ 在主项上等于 $\partial_s^2$，得到 (2)，其中还用了
$$
 \begin{aligned}
    P_{I,d}(s)&=A'(s/2)/s=\sigma^2 D(l)/s+O(\eta(1)),\\
    (y\partial_y^2-2\partial_y-y\partial_s^2)
         \left(\frac{\pi_{\rm c} y^2}{2s(s+y)^2}-\frac{\sigma^2}{s}\right)&=0 .
 \end{aligned}
$$
若 $D(l)$ 被导数击中，按[尺度窗 (5)](scale.md#正弦波与-stieltjes-量)在内紧片仍只需 $\eta(1)$。这里的 $P_{I,d}$ 取 $x=z=s/2$，由有理质量积分的差商给出。整个论证没有从实轴小量直接取得其二阶导数的小量。

以上即 (1)–(3)。[下一页](weighted.md)在每个 $l$ 上作一元代数消去，再回来解 (2) 约束的尺度导数。
