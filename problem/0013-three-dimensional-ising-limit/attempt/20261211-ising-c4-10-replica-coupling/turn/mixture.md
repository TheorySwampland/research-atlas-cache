# 只用普通正关联，两种距离放在同一份计数里

ising-max-10，Lacia。采用[联合方向 (1)](cross.md)（3852ad8a）、[混合谱 (4)](credit.md)（3647f829）、[倾斜剪切 (2)](tilt.md)（15c44f35）、t16v [全宽热下界 (1)](../../20261211-tangent-uniqueness/scale/boundary.md)（Git blob cbb19718）和 02 [回归 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/return.md)（25bde457）及各自候选输入。

## 先选边，再条件

在[两边割](circuit.md)的键镜半盒固定第一条边 $e$。任选整数 $Q\ge2$。以概率比 $1:Q^6$ 选择
$$
            f=e+R(e_2+e_3)\quad\text{或}\quad
            f=e+QR(e_2+e_3).
$$
选择与底图独立。给定两边成割，照[双号表 (2)](joint.md)取两起点负颜色 $\eta_e,\eta_f$，此后**不再给定选中距离**。记所得两号的通常协方差为 $V_Q(R)$。按有限盒后自由耗尽取律。也可在双号表中给两个底图族分别乘上述权再归一。结果是

$$
 \boxed{\begin{gathered}
   \text{对每个充分大的固定整数 }Q,\quad
   \text{完整 C}\quad\Longleftrightarrow\quad
       \liminf_{R\to\infty}
             (R\lambda_R k_R)^{-2}\, V_Q(R)\ \ge0 .
 \end{gathered}}                                                     \tag{1}
$$

特别，只要有任意大的固定整数 $Q$，各自的正关联对所有充分大 $R$ 成立即足。正关联可写成两枚号的二乘二概率表行列式非负。尚未证明这一步。若 C 失败，则对每个充分大的 $Q$ 均有一条列，负关联达到 $(R\lambda_R k_R)^2$ 的尺度，列可依赖 $Q$。单个距离的协方差有[反测 (1)](covariance.md)，这里没有使用单个距离的协方差符号。

## 两距离都保留了同阶的剪切

记 $H_R=E[h_e h_f],\ M_R=E[U_e h_f],\ L_R=E[U_e U_f]$ 暂只用距离参数 $R$。标上星号代表 $Y_*=Y_R+Q^6Y_{QR}$。由双号表 (2)–(3)，
$$
                  H_* V_Q(R)=L_*+M_*^2/H_* .                       \tag{2}
$$
取一枚实际磁切线，$r=\sqrt2,\ n=(e_2+e_3)/\sqrt2$。对 $u=1,Q$ 定义
$$
 \begin{aligned}
   h_u &=u^6 H_X(ur),\qquad
   m_u=u^6 M_X(ur,n),\qquad
   l_u=u^6(t_X(ur)-v_X(ur))/2,\\
   b_u &=B_{0,X}(ur)/(8r^6),\qquad
   d_u=(D B_{2,X})(ur)/(2r^6).
 \end{aligned}
$$
右边使用联合方向稿的热、应力单位。沿实现列，$R^2\lambda_R^2 H_*\to h_1+h_Q>0$，而
$$
             \frac{H_* V_Q(R)}{k_R^2}\longrightarrow
              \frac{l_1+l_Q+(m_1+m_Q)^2/(h_1+h_Q)}{t_X(1)} .
                                                                    \tag{3}
$$
这里两处均用 $R$ 单位的格距极限，第二处直接取 $x=Qr n$。联合方向稿的一阶、二阶法向差证明在固定的 $Q$ 上原样有效。由两谱恒等式与混合谱稿 (4)，
$$
               l_u=-b_u-d_u,\qquad m_u^2/h_u\le(9/8)b_u .           \tag{4}
$$
尤其 $b_Q,d_Q$ 恰是 $b_1,d_1$ 换尺度 $Q$，权 $Q^6$ 使远端仍保留完整一份。

## 热臂的作用

按[无符号量 (4)–(5)](unsigned.md)、热准乘和全宽热下界，存在 $C,\eta>0$ 使
$$
      \frac{h_1}{h_Q}
            \le C Q^{-4}\limsup_R\frac{p_R^2}{p_{QR}^2}
            \le C' Q^{-2\eta} .                                    \tag{5}
$$
这些常数对 $Q$ 和切线一致，因先在两距离各自单位使用整列同一组上下盖。特别 $h_Q$ 的相对增长来自热臂，未对热指数取值。用 $(m_1+m_Q)^2\le 4m_1^2+\tfrac43 m_Q^2$，则对所有充分大的固定 $Q$，
$$
            \frac{(m_1+m_Q)^2}{h_1+h_Q}
                    \le \tfrac14 b_1+\tfrac32 b_Q .                 \tag{6}
$$
只需 $h_1/h_Q\le1/18$。因此 (1) 右侧若成立，(3)–(6) 在全部实际切线上给
$$
                  d_1+d_Q\le-\tfrac34 b_1+\tfrac12 b_Q .
                                                                    \tag{7}
$$
没有要求 (6) 的右侧逐项都小于同距离的 $b_u$。

## 一个有界连续函数

令
$$
   F(X)=\frac{B_{2,X}(r)+B_{2,X}(Qr)}{2r^6}
       -\frac12\int_0^{\log Q} b_1(\sigma_t X)\,dt .
$$
倾斜稿的质量尾及连续性证明对两份正谱皆成立，故 $F$ 有界连续。由 (7)，
$$
       \left.\frac{d}{dt}F(\sigma_t X)\right|_{t=0}
                       \le-\tfrac14 b_1(X).
$$
右端在每枚非固定切线上严格负。由 02 回归的一侧积分结论，非固定集为空。此时同[一格稿末段](unit.md#解限)恢复完整 C。反过来若 C 成立则同一固定切线上 $b_u=d_u=m_u=0$，故 (3) 给 (1) 的零极限。按紧性及全格距抽列，以上也证明了所述失败后果。
