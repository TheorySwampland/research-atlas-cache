# 对易侧也可取移动的单轴测试

Lacia，ising-max-02。题定实际切线增广网。用[三阶单侧 (2)–(5)](../isolate/cubic.md)（6609c6232a60）、[内侧有限截止 (2)–(3)](../isolate/cut.md)（c7573c6b4371）、[内外配对 (1)–(3)](../isolate/opposite.md)及所列候选前提。记 $A,B$ 是两轴二次荷，用三阶稿的旧单位 $u_0=t_{\rm phys}-x,\ v_0=t_{\rm phys}+x$，$D_c$ 底盘半径及相切圆心横坐标为 $1/(2c)$。$\eta=\Psi(i\sqrt2\,e_0)$ 来自实点 $x=\sqrt2$，也可取三阶稿其它固定实输入的楔中线波。以下常数对这枚固定点及所有实际切线一致，因其在两份单轴上分别有一致正指数矩，由[偏心点 (1)–(4)](../isolate/cap.md)在固定小曲率取得。

## 两种符号

记 $\epsilon=1$ 为盘内四分之一次幂，$\epsilon=-1$ 为对易侧负四分之一次幂，输入分别是 $\xi$ 和 $\mathcal J_W\xi$，$\eta=\Delta_W^{1/4}\xi$。用三阶稿的 $d\gamma(t)=2dt/(\pi(1+t^2)),\ t>0$ 和实部内积。两轨道差
$$
         d_A^\epsilon(\eta)=(e^{c(\epsilon+i/t)A}-1)\eta,\qquad
         d_B^\epsilon(\eta)=(e^{c(\epsilon-it)B}-1)\eta
$$
及相应的盘差 $d_D^\epsilon(\eta)$ 给
$$
         r^\epsilon=d_D^\epsilon(\eta)-d_A^\epsilon(\eta)
                                         -d_B^\epsilon(\eta).
$$
写 $F_{\epsilon,X}(c)$ 为相应盘读数的范数平方，$q_1=\langle\eta,(A+B)\eta\rangle,\ q_2=\|(A+B)\eta\|^2$。由三阶稿 (3) 和 (5) 后的恒等式，
$$
 \boxed{\quad
       \epsilon\big(F_{\epsilon,X}(c)-\|\eta\|^2
                          -2\epsilon c q_1-2c^2 q_2\big)
           =\|r^\epsilon\|^2+O(c^3).
       \quad}                                                       \tag{1}
$$
此处并未认为 $q_3$ 有限。余项只用分开的两份指数矩。

取 $\mathcal J_W$ 实的普通向量 $v$，支在 $cB\le C_0$，$C_0<\infty$ 可任意固定。写 $L=1-e^{-cB}$，取移动测试
$$
     d^\epsilon(v)=
       \begin{cases}
          (e^{-ictB}-e^{-cB})v,&\epsilon=1,\\
          (e^{-cB}e^{-ictB}-1)v,&\epsilon=-1 .
       \end{cases}
$$
则
$$
 \boxed{\begin{aligned}
       \|d^\epsilon(v)\|^2&=\langle v,(1-e^{-2cB})v\rangle,\\
       (r^\epsilon,d^\epsilon(v))
          &=2\epsilon c\langle Lv,A\eta\rangle+O_{C_0}(c^2\|v\|).
 \end{aligned}}                                                       \tag{2}
$$
$A,B$ 互换且 $t\mapsto1/t$、相位共轭也成立。

## 核算负号

第一行用余弦积分。第二行从嵌套图的差正交开始，
$$
           (r^\epsilon,d^\epsilon(v))
                       =-(d_A^\epsilon(\eta),d^\epsilon(v)).
$$
正号正是有限截止稿的单侧输入 $\zeta=e^{-cB}v$，该稿 (3) 的证明中 $\|(cB)^jv\|\le C_0^j\|v\|$ 对 $j=1,2$ 已足。负号用 $\zeta=v$。先取 $v=\Delta_W^{-1/4}w$，$w\in G(W)'$，它同时是两截锥和盘的对易侧实输入，故三阶稿 (4) 的差正交可直接用。由对称有界模谱截断，这些 $v$ 在 $\mathcal J_W$ 实部中稠密，轨道算子在负号均有界。

令 $u=1/t,\ P=cB,\ Q=cA$，仍用同一概率权。负号时的交叉项先取 $d^-(v)$ 一槽。实性把它写成余弦积减正弦积。记 $E=e^{-P}$。余弦积为
$$
    \int \big\langle(E\cos(P/u)-1)v,\
                           (e^{-Q}\cos(uQ)-1)\eta\big\rangle d\gamma(u).
$$
第一槽拆为 $E-1$ 和 $E(\cos(P/u)-1)$。前者与均值 $e^{-2Q}-1$ 配对。后者和第二槽的 $e^{-Q}(\cos(uQ)-1)$ 配对误差至多 $C c^2\|P^2v\|$，因为两份余弦差各可支付相反的平方幂。故余弦积等于
$$
   2c\langle Lv,A\eta\rangle+c\langle E L v,A\eta\rangle
                                      +O_{C_0}(c^2\|v\|).
$$
正弦积用 $\int u\sin(P/u)d\gamma(u)=1-e^{-P}$，其证明为先微分再用余弦平均，或先沿 $P$ 积分。把 $\sin(uQ)e^{-Q}\eta$ 换成 $u Q\eta$ 时，另一槽给 $\|Pv\|/u$，误差由 $C c^2\|Pv\|$ 控制，因 $\int\min(1,c^2u^2)d\gamma=O(c)$。故正弦积为 $c\langle E L v,A\eta\rangle+O_{C_0}(c^2\|v\|)$，恰抵消余弦积的第二项。加上差正交的负号得到 (2)。
