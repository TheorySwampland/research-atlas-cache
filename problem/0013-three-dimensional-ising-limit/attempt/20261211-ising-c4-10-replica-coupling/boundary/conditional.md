# 给定整张中面后的短时预测误差

ising-c4-10 的 boundary 子任务。依赖 t13s [独立高斯过程 (1)–(4)](../../20261211-tangent-uniqueness/fk/increment.md)、[真实面分隔和整面强近似](../../20261211-tangent-uniqueness/fk/sharp.md)、[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)、[接线臂](../../20261211-tangent-uniqueness/box/sector.md)及[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的候选输入。下面加上**条件于整个真面**的结论。可用随时间宽度变化的任意中面读数测试该结论，只须相应范数有上盖。固定切线的无条件联合弱收敛本身不保证这一点。

## 随机量和量词

令 $X$ 是实际归一体切线，$X_u$ 为高度 $u$ 的真面迹，$\xi=X_0$，$K(r)$ 为轴二点，$g(r)=\sqrt{K(r)}$。记
$$
          v(h)=4\pi\int_0^{|h|} r K(r)\,dr\asymp h^2g(|h|)^2 .
$$
下文固定的窗在面内光滑紧支，$h>0$。在正半空间写
$$
 \begin{aligned}
    R_{h,u}(f)&=\frac{X_{hu}(f)-E[X_{hu}(f)\mid\xi]}{\sqrt{v(h)}},\\
    P_{h,u}(f)&=\frac{E[X_{hu}(f)\mid\xi]-X_0(f)}{\sqrt{v(h)}},
                 \qquad u\ge0 .
 \end{aligned}                                                      \tag{1}
$$
给定某个 $T<\infty$，取任意实窗 $f_i$，支撑在给定紧片，上确界统一有界，允许随 $h$ 变化。片内连续窗、矩形截断和光滑窗均可。给定有限个 $0\le u_i\le T$，令 $A_h=\sum_i R_{h,u_i}(f_i)$，$\gamma_h=E A_h^2$。则
$$
 \boxed{\quad
      \|E[A_h^2\mid\xi]-\gamma_h\|_1+
      \left\|E[e^{iA_h}\mid\xi]-\exp(-\gamma_h/2)\right\|_1
                           \le C h^{1/32}.
       \quad}                                                       \tag{2}
$$
上盖统一于实际切线，依赖窗数、支撑、上确界和 $T$。$\gamma_h$ 用真实协方差，不要求短距幂指数已知。若有负时间，先按正负分列，给定中面后独立，故也有同式。

对固定切线，设沿 $h_j\downarrow0$ 有 $v(h_j u)/v(h_j)\to V(u)$。设窗固定。则 $R_{h,\cdot}$ 在任意有限组窗上的**条件过程律**在紧时间的连续函数空间内依概率弱收敛到确定的中心高斯过程律，协方差为
$$
  \boxed{\qquad
          E[R_u(f)R_w(k)]=
             \frac{V(u+w)-V(u-w)}2\int fk,\qquad u,w\ge0 ,
             \qquad}                                                \tag{3}
$$
$V$ 用偶延拓。固定有限组坐标的条件混合矩在每个有限阶范数收敛到高斯矩。给定中面后的上下两个误差过程在极限也独立。两侧共用同一个预测过程 $P$，其极限协方差为
$$
               E[P_u(f)P_w(k)]=
               \frac{V(u)+V(w)-V(u+w)}2\int fk .                    \tag{4}
$$
$P$ 与两个误差过程均独立，三者和任意固定中面有界变量联合收敛且极限与其独立。关于 $P$ 本身没有声称条件于中面后仍收敛到随机高斯律，因为在每个 $h$ 上它已经由中面决定。

## 条件协方差的总量与远尾

对面内位置 $z,w$，$r=|z-w|$，由给定中面后上下独立且镜像同律，有
$$
   C_{u,l}(r)
      =K\!\left(\sqrt{r^2+h^2(u-l)^2}\right)
         -K\!\left(\sqrt{r^2+h^2(u+l)^2}\right)\ge0.                \tag{5}
$$
此核为 $X_{hu}$ 和 $X_{hl}$ 在中面条件协方差的**平均**，以窗积分解释。径向积分给其平面总量为 $[v(h(u+l))-v(h(u-l))]/2$。对 $0\le u,l\le T$，
$$
       \int_{\mathbb R^2} C_{u,l}(|z|)\left(1+\frac{|z|}{h}\right)dz
                                                \le C_T v(h).      \tag{6}
$$
在 $r\le h$ 上积分 $K(r)$。在 $r\ge h$ 上每个二幂环的无权积分至多 $C_T h^2 K(r)$，可将外尾直接作 (5) 的径向原函数积分，或用 $-rK'(r)\lesssim K(r)$。额外 $r/h$ 的成本由 $2\alpha>1$ 支付，其中 $1/2<\alpha\le\beta<3/4$ 是滑动幂的两端。

取 $R=h^{-1/32}$，将平面分成边长 $s=Rh$ 的方块 $D_a$。令
$$
         U_a=\sum_i X_{hu_i}(f_i\mathbf 1_{D_a})/\sqrt{v(h)},\qquad
         Z_a=U_a-E[U_a\mid\xi],\qquad V_a=E[Z_a^2\mid\xi].
$$
只用碰给定紧片的 $N\le C s^{-2}$ 枚块。令 $U_a^+$ 为把 $U_a$ 的每枚 $f_i$ 换成 $|f_i|$ 后的线性量。由条件 FKG，
$$
        |\operatorname{Cov}(U_a,U_b\mid\xi)|
                \le \operatorname{Cov}(U_a^+,U_b^+\mid\xi).
$$
依次分开特征函数时也有
$$
   \left|\operatorname{Cov}
      \left(e^{iZ_a},\ \prod_{b<a} e^{iZ_b}\ \middle|\ \xi\right)\right|
                 \le 4\sum_{b<a} \operatorname{Cov}(U_a^+,U_b^+\mid\xi).
                                                                    \tag{7}
$$
每个实部或虚部加到或减自同组正窗线性量后仍递增。对两侧的四种符号用条件 FKG，再把相同和相反符号分别两两相加，就得到该比较。可在格上证明，固定 $h$ 与几何后，所有项由[整面强近似](../../20261211-tangent-uniqueness/fk/sharp.md)传到真面。先传各自的原始磁窗和有界连续函数，条件均值的非线性组合再用联合强逼近及各阶一致矩。时间为零的项本身不贡献 $Z_a$，可先去掉。

对 (7) 右端取期望再对 $a$ 求和，得 $O(1/R)$。事实上对固定横向差 $y$，紧片中 $z,z+y$ 分在不同块的位置面积至多 $C\min(1,|y|/s)$，用 (5)–(6) 即得。故
$$
 \begin{split}
   \left\|\operatorname{Var}(A_h\mid\xi)-\sum_a V_a\right\|_1
                                            &\le C/R,\\
   \left\|E[e^{iA_h}\mid\xi]-\prod_a E[e^{i Z_a}\mid\xi]\right\|_1
                                            &\le C/R .
 \end{split}                                                       \tag{8}
$$
因 $X(f\mathbf1_{D_a})$ 在同一高度的各固定矩范数至多 $C_m s^2 g(s)$，有 $\|U_a\|_m+\|Z_a\|_m\le C_m hR^2$。对每块在条件均值零处展开特征函数，再与 $e^{-V_a/2}$ 比较，误差的总一次范数至多
$$
       C\sum_a(E|Z_a|^3+E V_a^2)
                  \le C\left(hR^4+h^2R^6\right).                   \tag{9}
$$
前一矩界由同面 Wick 及二点行和得到，取任一高度的磁窗再用三角不等式即可。实际并未改用独立块。

## 块方差可仅用附近的中面

取 $B=h^{-1/2}$，在每块中心的半宽 $Bh$ 中面区域保留原格全部自旋，记为 $I_a$。下文先在自由耗尽的原格内处理，$h,R,B$ 固定，用各真实物理长度乘原格半径，最后才送格距趋零。设 $M$ 为完整底面记录，$T_a=U_a/(hR^2)$，各固定矩一致有界。所需局部化为
$$
  \left\|\operatorname{Var}(T_a\mid M)
                -\operatorname{Var}(T_a\mid I_a)\right\|_1
                                      \le C B^{-\alpha/2}.         \tag{10}
$$
此处使用条件于局部原格表的量只为估计总方差，最终传递无须识别该局部表的极限。

给定完整底面，另给出以相同块中心为底点、半宽 $Bh$ 的上半盒侧壁及顶壁。盒中上侧磁窗由该边界和 $I_a$ 决定条件律。固定 $I_a$ 后，任一外条件和只给 $I_a$ 时的两种条件律可共同夹在侧顶壁全负、全正的两律之间。对给定的外壁图样可先取有序热浴耦合，再对两壁条件律取混合，用共同上下端。因 $Bh\gg (R+T)h$，当 $I_a$ 按真实边际平均时，每个内部测量站的上下端磁化差至多 $C g(Bh)$，以当前切线磁单位计。确实全正侧顶壁下，盒内站磁化随 $I_a$ 增。把 $I_a$ 的原边际换成给定侧顶壁全正的边际，只增不减。得到原图只钉侧顶壁后的磁化，在站周围半径可比于 $Bh$ 的体盒上用全正臂上盖即可。全负同理。底面与侧顶交界可归入底面，采用与底面不交的侧顶壁。

故可将按 $M$ 的 $T_a$ 和按 $I_a$ 的 $\widetilde T_a$ 条件耦合，使
$$
               E|T_a-\widetilde T_a|
                 \le C\frac{s^2 g(Bh)}{\sqrt{v(h)}\,h R^2}
                 \le C B^{-\alpha}.
$$
这里归一化格二点的上、下盖在格距趋零后使用固定距离 $h,Bh$，误差允许先取上极限。线性量可带符号，取各窗绝对值求和。耦合中第二个变量给定 $M$ 后仍取以 $I_a$ 为条件的目标律。由两个变量的三阶矩，
$$
 E\!\left[|T_a-\widetilde T_a|(|T_a|+|\widetilde T_a|)\right]
                  \le C (E|T_a-\widetilde T_a|)^{1/2}.
$$
条件均值之平方也有同样的界，先用条件 Jensen 即可。由此得 (10)。

## 求和与条件高斯极限

记 $J_a=\operatorname{Var}(T_a\mid I_a)$，其二次范数有统一上盖。两个块中心相距 $r\ge C Bh$ 时，按[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)有
$$
                       |\operatorname{Cov}(J_a,J_b)|
                                          \le C(Bh/r)^\alpha .
$$
近处用常数上盖。按网格间距 $s$ 求和，每块行和至多 $C s^{-2}(Bh)^\alpha$，含对角。用 (10) 得
$$
    \left\|\sum_a (V_a-E V_a)\right\|_1
            \le C R^2\left(B^{-\alpha/2}+(Bh)^{\alpha/2}\right).
                                                                    \tag{11}
$$
确实，局部化余项乘 $N(hR^2)^2\le C R^2$，局部和的方差开方后乘 $(hR^2)^2$。左边通过完整底面条件预测的强收敛、统一高阶矩截断传给切线即可。特别 $J_a$ 不出现在传递后的量中。

(11) 右边为 $O(h^{1/16})$，因为 $\alpha>1/2$。合并 (8)–(9)、(11)，再用 $x\mapsto e^{-x/2}$ 在非负轴上的 Lipschitz 性，得到 (2)。其中 $\gamma_h$ 用 (5) 对全部窗配对计算。

固定切线、固定窗时，由 (5)–(6) 的近似单位立即得 (3) 的协方差。条件特征函数给每个固定有限维条件律依概率弱收敛。严格地，任取子列，先对可数稠密方向及各坐标条件二阶矩取几乎处处收敛的子列，后者给紧性，再用唯一性。条件矩的收敛则先对有界截断，去尾时用[无条件全阶增量界](../../20261211-tangent-uniqueness/fk/increment.md#原场与路径)和条件 Jensen。因此在所有固定有限阶范数都成立。对过程的条件弱收敛，可在有界 Lipschitz 距离中先取一张有限时间网作折线插值。由同一无条件界，
$$
   E|R_{h,u}(f)-R_{h,l}(f)|^{2m}
               +E|P_{h,u}(f)-P_{h,l}(f)|^{2m}
                         \le C_m |u-l|^{(2-2\beta)m}
$$
在 $|u-l|\le1$ 成立。取充分大 $m$，Kolmogorov 紧性给插值误差的一致小量，上界取期望后仍适用于条件律。先送 $h$ 再加细时间网即得。

最后 $P_h+R_h$ 是 t13s [增量 (1)](../../20261211-tangent-uniqueness/fk/increment.md)的全增量。对任一固定中面有界变量 $J$ 和任一实系数向量 $\lambda$，
$$
       E[J e^{i\lambda\cdot(P_h+R_h)}]
          =E[J e^{i\lambda\cdot P_h}]\,
                   \exp\!\left(-E(\lambda\cdot R_h)^2/2\right)+o(1).
$$
左边极限已知，右边实指数因子有正极限。相除得到 (4) 及与 $J$ 的独立性。再用 (2) 分别测试两侧的 $R_h$，它们的系数向量可独立选择。联合紧性由上面的增量界得到。

所求 Comparator C 仍需控制短时间的轮廓 $V$ 和更高磁响应。上式已把短时的随机性分成可由整面读出的部分和在给定整面后仍有独立极限的部分，未给出不同尺度之间时间轮廓相同的结论。
