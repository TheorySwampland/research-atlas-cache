# 窄角响应中保持同一楔的平直测试

**ising-05 子研究，Lacia 的条件证明。** 用本端[零旋转角窗 (1)、(3)](../action/filter.md)、[对数频带 (1)–(9)](../action/logband.md)、[同楔交换差 (1)–(3)](../boost/notch.md)、07 [全光线公式 (2)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)及 08 [应力图上盖 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)。本页给出一种绕开负 $v$ 侧 $u$ 漂移的手段。只得到带模权估计及一份高 $a$ 余项，没有将一次对数改成定宽。

## 量与结论

沿用[角窗稿](../action/filter.md)的 $(u,v,y)$ 及 $(a,b,k),B,N$。$R_\theta=e^{i\theta N}$，$e^{isB}$ 使 $v$ 放大 $e^s$。$C$ 为紧含左楔的有界局域元，经小紧支 Poincaré 群卷积磨光，$C_\delta=W_\delta C W_\delta^*$，$W_\delta$ 把动量变为 $(\delta^2a,b,\delta k)$，$\Omega$ 为真空。取实或复
$$
 h\in C_c^\infty((\eta,2\eta)),\qquad
       \widehat g\in C_c^\infty((q_0,q_1)),\qquad 0<q_0<q_1 .
$$
$\eta>0$ 固定。反演相位为 $e^{i\alpha u+i qy}$。记
$$
  A_0=\int h(u)e^{iua}H_{n,g}e^{-iua}du,\qquad
  \chi\in C_c^\infty((-b_1,-b_0)),\qquad 0<b_0<b_1 .
$$
因此正确驻相在 $v>0$。考虑 $R\to\infty$，$R\le \delta^{-8}$。两种角中心 $\theta_0=\pm R^{-3/4}$，置
$$
   Y=\delta^{-1/2}R_{\theta_0}\chi(N/R) A_0 C_\delta\Omega,\qquad
        P_B=(1+e^{-2\pi B})^{-1/2}.
$$
存在由下文一枚时空 Schwartz 窗的类时部分给出的向量 $D$，使
$$
 \boxed{\qquad
     \|P_B(Y+D)\|\le C R^{-1/2}+O_m(R^{-m})
                                    \quad(m\text{ 固定}).
       \qquad}                                                       \tag{1}
$$
若 $\theta_0<0$，可取 $D=0$。若 $\theta_0>0$，则对某个 $c>0$，
$$
 \boxed{\quad
   \|\mathbf1_{a<c R^{3/4}}D\|\le C_m\delta^m,\qquad
   \|D\|\le C_m\delta^{-1/2}R^{-m}
                              \quad (m\text{ 任意固定}).
       \quad}                                                        \tag{2}
$$
常数允许依赖实际源及上述测试。没有将 (2) 首式与 (1) 直接相乘。$P_B$ 不保持低 $a$ 段。

## 解析张量

取 $\kappa(s)=\int e^{-isw}\chi(w)dw/(2\pi)$，$\omega$ 是实光滑紧窗，支在 $(-1/2,1/2)$，零附近为一。定义
$$
     \zeta(\theta)=R\kappa(R(\theta-\theta_0))
                         \omega((\theta-\theta_0)/|\theta_0|).
$$
在积分变量 $(\alpha,q,\theta)$ 取**平直相位**
$$
   e^{i\alpha u+i q y+i\gamma v},\qquad
             \gamma=-q\theta,\qquad D_0=q^2-2\alpha\gamma .
$$
固定 $0<\beta_0<1/2$。在 $\operatorname{Im}\alpha<0$ 用主支取
$$
      z=\sqrt{D_0},\qquad
      w=-\frac{2\gamma}{q+z},\qquad
      \mathcal P=\exp\!\left(1-(q^2/D_0)^{\beta_0}\right)
                                           n(w)^{\otimes2},
      \qquad n(w)=n+w e+w^2 d/2 .
$$
实轴取下半面边值，$D_0=0$ 处补零。完整时空窗为
$$
      F_R=\int e^{i\alpha u+i q y-i q\theta v}\,
              \widehat h(\alpha)\widehat g(q)\zeta(\theta)\,
                  \mathcal P(\alpha,q,\theta)\,
                                  \frac{d\alpha\,dq}{(2\pi)^2}\,d\theta .
                                                                    \tag{3}
$$
角、张量和 Fourier 单位与本端角窗稿 (1) 相同。按 $D_0>0$ 和 $D_0<0$ 切为 $F_R^+$ 与 $F_R^-$。切开后都为 Schwartz 窗。确实 $\Re z\ge0$，$|q+z|\ge q$，指数模在分支点附近受 $C\exp(-c|D_0|^{-\beta_0})$ 上盖，因 $\cos(\pi\beta_0)>0$。任意有限阶实导数在分支点都消去。远离该点，各阶导数有固定多项式上盖，可由 $\widehat h$ 的快速尾支付。$\theta$ 到 $\gamma$ 的 Jacobian 模为 $q$，有固定正下盖。$F_R^-$ 要求 $|\alpha|\ge c R^{3/4}$，故所有固定 Schwartz 半范数为 $O_m(R^{-m})$，任意 $m$。这一步未除 $\sqrt\delta$。

完整的 $F_R$ 严格支在 $u\ge\eta$。固定 $q,\theta$，将 $\alpha$ 积分下移，张量在下半平面一致有界，而 $\widehat h$ 有正的支撑余量。可先用一条下半面水平线，再用支撑及实方向分部积分把虚部送到负无穷。**切开后不使用此支撑**。

对任意固定阶 Schwartz 半范数，$F_R$ 在 $v\le0$ 的限制都为 $O_m(R^{-m})$，任意 $m$。说明此处用法。先取 $|\alpha|\le cR^{3/4}$，$c$ 充分小，保证 $D_0$ 与零有固定余量。对 $\mathcal P$ 在 $\theta=\theta_0$ 用任意高阶 Taylor 展开，导数上盖只按 $|\alpha|$ 的多项式增长。每一项撤去 $\omega$ 后在 $v$ 变量含有
$$
               e^{-iq\theta_0 v}\chi^{(j)}(-qv/R),
$$
故在 $v\le0$ 严格为零。撤 $\omega$ 的误差由 $|R(\theta-\theta_0)|\ge c R^{1/4}$ 的任意阶尾控制。任意有限个位置权、导数都可先在频域处理，给 $R$ 的固定幂，Taylor 余项由 $\kappa$ 的加权一次矩给任意预定逆幂。具体 $\theta$ 导数每次最多损失一个 $R$，在积分余项中同时少一阶零点亦只损失一个 $R$。$\alpha$ 的多项式矩全部可积。剩余高 $\alpha$ 部分用 $\widehat h$ 的快速尾即可。另有对任意固定阶半范数 $p_j$，
$$
     p_j(\mathbf1_{u\gtrsim U} F_R)
                        \le C_{j,l} R^{C_j}U^{-l},\qquad U\ge1 ,
$$
截断取光滑且在 $u\le U/2$ 时为零。因为多付 $u^l$ 只在频域多做 $\alpha$ 导数，$\zeta$ 不动，$R$ 的幂不随 $l$ 增长。

## 在同一楔估交换差

完整窗与 $C_\delta$ 的交换差对真空满足
$$
       \|\delta^{-1/2} P_B[T(F_R),C_\delta]\Omega\|
                                            \le C_m R^{-m}.        \tag{4}
$$
在 $u\le 2/\delta$，$v>-c_C/2$，与 $C_\delta$ 的支撑严格类空，因为后者有 $u\ge c_C/\delta^2,\ v\le-c_C$。可用光滑分割。$u\ge1/\delta$ 的代价按上节最后的任意次尾部及应力图上盖吸收。余下 $v\le-c_C/4,\ u\ge\eta$ 的全部支撑在固定左楔，不随 $\theta$ 转动。将窗按原点二幂盒平滑切分，逐盒应用[同楔交换差 (2)](../boost/notch.md)，盒半宽的二次损失和项数由更高固定阶 Schwartz 半范数吸收。这给 (4)。与[原指数尾稿](../action/filter.md)相比，反侧尾的上盖现在**保留 $\sqrt\delta$**，代价是保留输出模权 $P_B$。

## 类空部分的精确换元

在 $D_0>0$ 取 $q'=z$、$\theta'=w$，有
$$
   q=q'+\alpha\theta',\qquad
   \gamma=-q'\theta'-\alpha\theta'^2/2,\qquad
   \theta=\theta'-\frac{\alpha\theta'^2}{2q}.
$$
$|\partial(q,\gamma)/\partial(q',\theta')|=q'$，故测度 $dq\,d\theta$ 变为 $(q'/q)\,dq'\,d\theta'$。$\mathcal P$ 的张量方向恰为 $n(\theta')^{\otimes2}$，三频相位为[真实角平均 (1)](../action/filter.md)的旋转相位。类空窗消去真空及伴随真空。下式在普通二次范数成立，
$$
 \delta^{-1/2}\|[T(F_R^+),C_\delta]\Omega
                 -R_{\theta_0}\chi(N/R) A_0 C_\delta\Omega\|
                                                \le C R^{-1/2}.    \tag{5}
$$
列出归一误差。换元后，按 $d\theta'$ 积分的法向及横向联合幅为
$$
   H(\alpha,q',\theta')=
    \widehat h(\alpha)\widehat g(q)\frac{q'}{q}
             \zeta(\theta)\exp\!\left(1-(q^2/q'^2)^{\beta_0}\right).
$$
在 $q\le0$ 或 $q'\le0$ 补零，变换前的支撑余量使其光滑。与
$\widehat h(\alpha)\widehat g(q') R\kappa(R(\theta'-\theta_0))$
之差至多 $C R^{-1/2}$，按下列范数衡量，
$$
    \int (1+|\theta'|)^m
               \|H(\cdot,\cdot,\theta')\|_{H^1_\alpha(L^2_{q'})}\,d\theta'.
$$
该范数上盖先对 $\alpha$ 逆变换再以法向坐标取一次、横向取二次范数的值乘角权。核对时先限 $|\alpha|\le c R^{3/4}$。两个角核在 $|\theta'|\asymp R^{-3/4}$ 外均可用任意次尾，因第一核已支在相应固定倍范围。带内 $\theta\mapsto\theta'$ 的导数在固定 $q'$ 下与一可比。两个横频差为 $O(|\alpha|R^{-3/4})$，其余振幅因子偏一同阶。角核的移位按 $R$ 计是 $O(|\alpha| R^{-1/2})$。固定 $q',\theta'$ 求一次 $\alpha$ 导数时，$R\partial_\alpha\theta=O(R^{-1/2})$。各项以 $\widehat h$ 及其导数的任意阶矩支付。为了直接按所示范数积分，可把 $\alpha$ 切成单位段，各段以 $C_n(1+|\alpha|)^{-n}$ 乘移位前后共同的 $\kappa$ 快降上盖，允许用多项式系数将两核换到同一个中心。余下高 $\alpha$ 段，$q'=q-\alpha\theta'$ 至多多项式大，$|\theta'|\le2|\theta|$，$q'$ 趋零时用平坦因子吸收，故误差任意次快降。

按[角窗稿 (3)](../action/filter.md#归一窄角源的测试费用)的同一 $\sqrt\delta$ 上盖，可用此范数的联合幅，先用光滑张量逼近再用法向平移与横向二次窗的一致上盖。高 $\alpha$ 及小 $q'$ 的截断可先对每个固定 $R,\delta$ 作，在真实应力 Schwartz 窗和上述幅范数中均可逼近。最后 $R_{\theta'} C_\delta\Omega$ 换回 $C_\delta\Omega$ 只需 $O_C(\delta |\theta'|)$ 的源图费用，因 $R_{\theta'} W_\delta=W_\delta R_{\delta\theta'}$。角窗尾的固定多项式权可和，得 (5)。

## 类时项与符号

若 $\theta_0<0$，$\gamma>0$。在 $D_0<0$ 有 $\alpha\ge cR^{3/4}$，按相位约定 $T(F_R^-)$ 使 $a$ 下降至少 $cR^{3/4}$，故杀真空。$C_\delta\Omega$ 在这样高的 $a$ 段的任意固定能量图范数至多 $C_m\delta^{2m} R^{-3m/4}$，由源平移光滑性和 $a W_\delta=\delta^2 W_\delta a$。按应力图界可将这一项吸收到 (1) 的余项。

若 $\theta_0>0$，$\gamma<0$，$T(F_R^-)$ 升高 $a$ 至少 $c'R^{3/4}$。取
$$
         D=\delta^{-1/2}[T(F_R^-),C_\delta]\Omega .
$$
按应力图界和类时窗的快速尾得 (2) 次式。首式只有 $C_\delta T(F_R^-)\Omega$ 需处理。$a$ 上相隔 $\Delta$ 的高到低块的算子范数至多 $C_m\Delta^{-m}\|\operatorname{ad}_a^m C_\delta\|$，用高低自伴算子的 Sylvester 逆逐次积分即可。此处 $\operatorname{ad}_a^m C_\delta$ 的范数至多 $C_m\delta^{2m}$。取 $c<c'/2$ 即给 (2)。合 (4)、(5) 得 (1)。

最后核对模权。$e^{isB}Ne^{-isB}=e^{-s}N$，故
$$
                 R_{\theta_0}^* B R_{\theta_0}=B-\theta_0 N .
$$
在 $N<0$ 时，$\theta_0<0$ 的无余项版本把该带上的 $B$ 向负侧移 $R^{1/4}$ 量级，恰落在 $P_B$ 变小的一侧。选 $\theta_0>0$ 时方向有利，却须处理 (2) 的高 $a$ 余项。把源沿 $v$ 左移 $V$，即乘 $e^{-i V b}$，则 $B$ 还会多移 $-V b$，并不修正前一符号。$B$ 与 $\log a$ 为 Weyl 对，故不能把 (2) 首行当作 $P_BD$ 的低 $a$ 上盖。这里尚未排除角频率向无穷逃逸。
