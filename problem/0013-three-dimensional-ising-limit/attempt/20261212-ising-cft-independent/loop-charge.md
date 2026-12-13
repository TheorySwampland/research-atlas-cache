# 有限闭线的热荷和两圈远距首项

取[圈间作用 (1)](line-limit.md)、[磁二点严格比较 (2)](line-strict.md)和[线外热读数 (1)](line-energy.md)。$\Gamma$ 取模二非零的固定闭线，尺度一，能装进固定盒，且存在奇环绕见证。记 $H_X(\Gamma;y)$ 为实际能量均值的相反数，$K_X$ 为[原格分离热二点](input.md)。则
$$
     \boxed{\quad
             Q_X(\Gamma)=\lim_{|y|\to\infty}
                    \frac{H_X(\Gamma;y)}{K_X(y)}>0 .
                    \quad}                                                 \tag{1}
$$
对两种固定形状，缩放至各自尺度 $a,b>0$，将参考点分别移至 $x,y$，记对应曲线为 $A,B$。设 $D=|x-y|\gg a+b$。有
$$
      \boxed{\quad
        e^{\mathcal W_X(A,B)}-1
             =Q_X(A)Q_X(B) K_X(x-y)
                  [1+O((a/D)^\zeta+(b/D)^\zeta)] .
          \quad}                                                            \tag{2}
$$
$\zeta>0$，误差常数对各自的尺度一致。$Q_X$ 平移不变。在没有 D 时，热荷与幂的关系只按下文的换尺读。

## 格上正性与下界

在直径 $O(L)$ 格距的盒内取一份填充。以 $W_L$ 为全正临界态上其翻号因子除以真均值，故 $E W_L=1$。按 t16v [热秩一 (1)–(3)](../20261211-tangent-uniqueness/thermal/rank.md)的泛函，
$$
                        -L_{\rm th}(W_L)\asymp p_L^{-1}.                    \tag{3}
$$
此处将原稿的 $L$ 改记为 $L_{\rm th}$ 以免与长度混淆。若更换紧支填充，对所有足够远的配对没有影响。上盖只用一次范数，需证严格下盖。

取半径 $r_i=D_0^i$ 的一枚格面，包住填充且有充分大的缓冲，$r_i\asymp L$。联合两份独立样本，全正为第一份，带线为第二份。其联合面边际相对两份原格参考的密度取奇奇投影 $h$，定义同[线外热量 (3)](line-energy.md)。这次改动在面**内部**，所以 $h$ 是正向锥消息，$J\pm K$ 两系数均非负，且密度由外部图样比较一致上盖。对任何面外偶函数 $F$，
$$
                  E[ h\,{\cal I}F]=
                            (EF-E[W_L F])/\sqrt2 .
$$
取下一面之外相距固定比例的两体窗平均之积除以 $q_L$，由[两种穿管 (2)](line-strict.md)右端有固定正下界。故 $h$ 向外传一步有固定的二次范数下界。

标准内消息 $a_i$ 取 t16v [正锥 (2)](../20261211-tangent-uniqueness/thermal/cone.md)的两窗消息，终点 $N$ 用标准外消息 $b_N$。以[严格配对和收缩 (2)–(3)](../20261211-tangent-uniqueness/thermal/contraction.md)的记号，$\ell_i^N(h)\ge c$ 对所有充分远 $N$ 一致，取 (3) 的精度小于上述一步再多传一步的下界即可。这一额外步的下界同样由更外体窗直接给出。于是
$$
                 E[h\,{\cal I} B_N]\ \gtrsim\ P(r_i,r_N)
                                            \asymp p_{r_N}/p_L ,
$$
$B_N$ 是生成 $b_N$ 的远窗积，包含磁归一。除以 $\operatorname{Cov}(\varepsilon_0,B_N)\asymp p_{r_N}$ 并在热荷定义中送 $N\to\infty$，得 (3)。

## 同列传递

格距 $1/R$ 时设 $L=aR$。对 $y$ 距参考点 $x$ 为 $D\gg a$，用两端热秩一 (3) 比较 $W_L$ 和 $y$ 处的近邻键。填充外取原格标架，得
$$
       \frac{\lambda_R(E A_{e_y}-E[W_L A_{e_y}])}
             {\lambda_R^2\operatorname{Cov}(A_{e_x},A_{e_y})}
          =\frac{-L_{\rm th}(W_L)}{\lambda_R}
                    [1+O((a/D)^\zeta+(RD)^{-\zeta})].                      \tag{4}
$$
左侧沿给定列收敛，先固定每个远点，再送 $D\to\infty$，由 (3) 得 (1) 及右侧主项的极限，$Q_X(A)\asymp\limsup_R p_R/p_{aR}$。对两套互离填充，$\operatorname{Cov}(W_{aR},W_{bR})$ 正是 (2) 左边的格版本，第二份按相应形状另取。再用两端热秩一和 (3) 直接给出 (2)。因 $p_{DR}/p_{aR}$ 有严格上滑动幂，可同时将左侧换成 $\mathcal W_X$，必要时缩小 $\zeta$。使用同一探针单位时有
$$
                   Q_X(a\Gamma)=L_X(a)Q_{X^{[a]}}(\Gamma)
$$
由[热换尺 (5)](limit.md)即得。若 D，则为 $a^e Q_X(\Gamma)$。

## 圆

另有 E 时，取[直线系数 (6)](line-energy.md) $h_*>0$，$K_X(y)=p^2 |y|^{-2e}$。半径 $a$、圆心在零、法向为 $z$ 轴的圆 $C_a$ 有
$$
   H_X(C_a;u)=h_*
         \left(\frac{2a}
              {\sqrt{(|u|^2-a^2)^2+4a^2 u_z^2}}\right)^e,\qquad
                   Q_X(C_a)=h_* (2a)^e/p^2 .                              \tag{5}
$$
从圆上 $(a,0,0)$ 反演，像直线在第一坐标 $-1/(2a)$、第三坐标零处，取反演因子除以像点到此直线的距离即得括号。故远距两圆的首项幅度完全由同一条直线上的负热一点评价给定。
