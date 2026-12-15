# 熵逆剂量的尖锐凸序与协方差反馈

沿用[熵稿 (1)、(4)–(7)](pressure-entropy.md)的 $W_V,I_V,t_c,L_c,\lambda_c,p_c$。用 $v_V=E_0 V^2$。令 $\lambda_*>0$ 为 $\lambda_*\tanh\lambda_*=1$ 的唯一根，置
$$
              c_*=1-\log\cosh\lambda_* .
$$
这就是 $p_{c_*}=1$。先取 $0<c\le c_*$。

## 从凸序得到原格上的严格比较

若 $A,B$ 为非零非负窗的中心对称磁化，可来自不同的格距或不同的图，$A\le_{\rm cx} B$，则
$$
 \boxed{\qquad
     \frac{L_c(B)^2}{L_c(A)^2}
       \ge 1+k_c\left(\frac{v_B}{v_A}-1\right),\qquad
                k_c=\frac{1-p_c}{\cosh\lambda_c}.
       \qquad}                                                     \tag{1}
$$
在 $c<c_*$ 时 $k_c>0$。若凸序成立且两律不同，则 $L_c(B)>L_c(A)$，这在端点 $c=c_*$ 仍成立。阈值 $c_*$ 对全体有限铁磁图上的磁化窗最优。

**证明。** 取 $t=t_c(B)$，写 $Z_V=E_0\cosh(tV)$，$N_V=E_0[tV\sinh(tV)]$，$P=N_B/Z_B\le p_c$。以 $\Delta$ 表 $B$ 减 $A$，有
$$
   I_B(t)-I_A(t)=\frac{\Delta N-P\Delta Z}{Z_A}
                           -\log(1+\Delta Z/Z_A)
                   \ge\frac{\Delta N-(1+P)\Delta Z}{Z_A}.          \tag{2}
$$
函数 $\phi(y)=y\sinh y-(1+P)\cosh y$ 满足
$$
                 \phi''(y)=(1-P)\cosh y+y\sinh y\ge 1-p_c .
$$
故 (2) 的右边至少是 $(1-p_c)t^2(v_B-v_A)/(2Z_A)$。用 $Z_A\le Z_B\le\cosh\lambda_c$，得 $t_c(A)\ge t$。另一方向，在 $A$ 上用 GHS 得
$$
        I_B(t)-I_A(t)
         =\int_t^{t_c(A)} s\operatorname{Var}_{s,A}(A)\,ds
         \le\tfrac12 v_A(t_c(A)^2-t^2).
$$
合并即为 (1)。若两律不同，凸序下 $Z_B>Z_A$，故 (2) 中的对数上盖严格。确实 $\cosh(tx)-t^2x^2/2$ 凸，而有凸序且同二阶矩的两律必相同。后一事实可将 $(x-u)_+$ 与 $(-x-u)_+$ 在 $u>0$ 积分，连续非负差的积分为零便给两条尾积分都相同。

在原格上，对任一在 $1/R$ 格胞上常值、紧支有界非负的窗 $f$，取 $V_R(f)=\sum_z \sigma_z\int_{(z+Q)/R} f$。由[逐层插入与共同胞内位置 (10)](order.md#原格上可证明的跨尺度序)，对任意实 $S\ge R$ 可在 (1) 取 $B=V_R(f)$，$A=V_S(f)$。因此有两个尺度的一侧差估计
$$
   \log L_c(V_R(f))-\log L_c(V_S(f))
       \ge \frac{k_c}{2}\log\frac{v_{V_R(f)}}{v_{V_S(f)}}.         \tag{3}
$$
这里只用 $\log(1+k(x-1))\ge k\log x$，$0\le k\le1$。同样可以对任一零场铁磁图增加非负键，所有偶矩按 GKS 递增。(2) 仍适用，因为 $\phi$ 的每个正偶次幂系数都是 $(2n-1-P)/(2n)!\ge0$。这直接给增键的 (1)，无需在两图之间构造自旋耦合。

**阈值的最优性。** 取两枚强正耦合自旋，异号概率 $\epsilon>0$ 很小。令
$$
        V_d=\frac{1+d}{2}\sigma_1+\frac{1-d}{2}\sigma_2,\qquad
                           0\le d<1 .
$$
它在同号事件取等概率的 $\pm1$，在异号事件取等概率的 $\pm d$，故 $V_0\le_{\rm cx} V_d$。若 $c_*<c<\log2$，令 $\epsilon\downarrow0$，则 $t=t_c(V_0)\to\lambda_c$ 且 $P=t W'_{V_0}(t)\to p_c>1$。固定足够小的正 $\epsilon$ 使 $P>1$。按 $d$ 在零展开得
$$
       I_{V_d}(t)-I_{V_0}(t)
          =\frac{\epsilon t^2(1-P)}{2Z_{V_0}}\,d^2+O(d^4)<0
$$
于充分小的 $d>0$。所以 $L_c(V_d)<L_c(V_0)$。这是真正的两站铁磁例子。由于 $V_0=(V_d+V_{-d})/2$ 且 $V_{-d}$ 与 $V_d$ 同律，它也给出下一节凸性阈值的最优性。

## 同一个阈值以下的范数

对任意共同中心对称且有全部实指数矩的有限维随机向量，给线性组合 $V$ 定义 (1) 号熵单位 $L_c(V)$，零变量取值零。则 $0<c\le c_*$ 时 $L_c$ 在模去零变量后为范数。此节下界不要求铁磁性或窗非负。

记 $t=t_c(V)$，$H=tV$，$P=E_t H$，$\Gamma_t(A,B)=\operatorname{Cov}_t(A,B)$。对任意方向 $A$ 写
$$
         a=\Gamma_t(A,V)/\Gamma_t(V,V),\qquad B=A-aV .
$$
令 $L=L_c$，则
$$
 \begin{aligned}
      \Gamma_t(V,V)\frac{D^2L(V)[A,A]}{L(V)}
          &=\Gamma_t(B,B)+\kappa_{3,t}(H,B,B)\\
          &\ge(1-P) E_t B^2 .                                      \tag{4}
 \end{aligned}
$$
等式对所有 $0<c<\log2$ 有效。证明取 $J(H)=E_H H-\log E_0 e^H$，其中 $E_H$ 表按 $e^H$ 倾斜。则
$$
      DJ(H)[K]=\operatorname{Cov}_H(H,K),\qquad
      D^2J(H)[K,K]=\operatorname{Var}_H(K)+\kappa_{3,H}(H,K,K).
$$
沿 $H(s)=(V+sA)/L(V+sA)$，$H'(0)=t B$，$H''(0)=-H D^2 L(V)[A,A]/L(V)-2a H'(0)$。用 $J(H(s))=c$ 及 $\Gamma_t(H,B)=0$ 得第一行。又由该正交性，第一行的右侧为
$$
          (1-P)E_t B^2+E_t(H B^2)-(E_t B)^2 .
$$
在按 $\cosh H$ 重权的零场概率下，后两项为 $E[H\tanh H\,B^2]-(E[B\tanh H])^2\ge0$，因为 $H\tanh H\ge\tanh^2 H$。得到 (4)。由 $P\le p_c\le1$，$L$ 的二阶方向导数非负。过零点的直线由绝对齐性直接凸，故给范数。特别是凸序和范数性质在同一个 $c_*$ 处具有尖锐阈值。

## 在正锥上的二次比较

回到非负铁磁源。下式上界使用[有号方向的 GHS 矩阵形式](pressure-current.md#插层时的第三累积量)，即 $\kappa_{3,t}(H,B,B)\le0$，允许 $B$ 有号。这一输入来自有限图的 Ding、Song、Sun 零场上盖和两枚辅助站的 Schur 补。于是
$$
 \boxed{\quad
 (1-p_c)\Gamma_t(A,A)
         +p_c\,\frac{\Gamma_t(A,V)^2}{\Gamma_t(V,V)}
 \ \le\ \frac{\Gamma_t(V,V)}{2L(V)^2}D^2(L^2)(V)[A,A]
 \ \le\ \Gamma_t(A,A) .
 \quad}                                                            \tag{5}
$$
中项按 (4) 及 $DL(V)[A]=a L(V)$ 恰等于 $\Gamma_t(A,A)+\kappa_{3,t}(H,B,B)$。左侧用 (4) 和 $E_tB^2\ge\Gamma_t(B,B)$。右侧在所有 $0<c<\log2$ 都成立。

特别地，取有限表 $V(x)=\sum_i x_i V_i$，每行 $V_i$ 为非零非负磁化窗。对 $x_i>0$，记 $\Gamma$ 为 $V_i$ 在 $H=t V(x)$ 下的协方差矩阵，$F(x)=L_c(V(x))^2$。由 (5) 和 $\Gamma$ 逐项非负，
$$
     \tfrac12 D^2 F(x)\preceq
      \frac{F(x)}{x^\top\Gamma x}\,\Gamma
       \preceq \frac{F(x)}{x^\top\Gamma x}\,
                     D_{(\Gamma x)/x}
       =\tfrac12 D_{\nabla F(x)/x}.                                \tag{6}
$$
第二步用加权平方差。$D_v$ 记对角阵。由链式法则，$y\mapsto F(\sqrt y)$ 在正锥上凹，连续到边界。这里只用 (5) 的上盖，所以对全部 $0<c<\log2$ 有效。若每对行在正场下的截断二点都严格正，则 (6) 的第二步在非径向严格，故平方坐标的凹性除射线外严格。

## 纯截断协方差反馈

设 $\rho_i>0$，定义
$$
   \Theta_c^{\rm ent}(\rho)=
      \max_{x\ge0,\ x\ne0}\frac{L_c(V(x))^2}{\sum_i x_i^2/\rho_i}.
$$
沿用任意 $0<c<\log2$。由 (6) 的齐次切平面，有
$$
       L_c(V(x))^2=\inf_{\rho>0}
                      \Theta_c^{\rm ent}(\rho)\sum_i x_i^2/\rho_i . \tag{7}
$$
确实在 $x>0$ 取 $\rho_i=x_i/(\Gamma x)_i$，切平面上界保证在 $x$ 取等；边界点可由 $x+\epsilon\mathbf1$ 从上逼近。

若各行之间截断二点严格正，最大值有唯一正方向。正性因为在缺失的一行补足极小的源，分子的一阶增益严格正，而代价从二阶才开始。唯一性来自平方坐标的严格凹性。以 $h=t_c(V(x))x$ 记这个方向的施场，$\Gamma_h$ 为该场的截断协方差，则它等价于下列方程的正解，
$$
 \begin{aligned}
       D_\rho\Gamma_h h&=\alpha h,\\
       J(h\cdot V)&=c,\qquad
       \Theta_c^{\rm ent}(\rho)=\frac1{\sum_i h_i^2/\rho_i},\\
       \alpha&=\lambda_{\max}(D_{\sqrt\rho}\Gamma_h D_{\sqrt\rho}).
 \end{aligned}                                                      \tag{8}
$$
前两行是 (7) 的取等条件和剂量定义，末行因为特征向量逐项正。反向同样由凹性保证驻点即全局最优。与[磁化反馈](feedback.md)的 $h\propto D_\rho m(h)$ 不同，(8) 使用的是同一非零场的截断二点，$\alpha$ 也由该场决定。

当 $c\le c_*$，范数性质使 $\Theta_c^{\rm ent}$ 对 $\rho$ 凸且一次齐次。把 $L_c(V(x))$ 写成正支撑线性型的上确界，再对 $x$ 最大化，便得一批非负线性型 $\sum_i\rho_i l_i^2$ 的上确界。因而在 (3) 的格胞输入下还可在每个端点重新选择所有站点的相对源强。具体地，把 $1/R$ 粗格胞中的 $f$ 质量作为 $\rho$，把 $1/S$ 细格胞中的质量作为 $\rho'$，则
$$
             \Theta_c^{\rm ent}(\rho')\le\Theta_c^{\rm ent}(\rho).  \tag{9}
$$
对每个共同胞内位置，将所有活站沿对应插层映射推到新站，(1) 给每条试探射线的分子不增，代价不变。随后对推前的质量表取平均，用凸性即得 (9)。零质量站直接删去。

(1)、(3)、(9) 都是不同实际格距的比较。它们尚未判定两种非比例窗各自收缩量之差的符号，也没有导出[熵稿 (10)](pressure-entropy.md)所需的逐小块下极限之和。
