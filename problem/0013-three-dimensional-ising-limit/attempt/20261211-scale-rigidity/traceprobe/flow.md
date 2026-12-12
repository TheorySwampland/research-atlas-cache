# 正高度的来源测度和面上两份配对的双向界

在[统一上盖](bound.md)的同一实际磁切线上，用 $q_D=E[\xi(\cdot)a_D]$、$l_D=E[V(\cdot)a_D]$ 表两份密度，$\nu_D=\nu_{a_D}$ 为[位置矩 (1)](../screen/moment.md)。用 [03 点标记][mark]、[曲线 (1)–(2)][curve]、[单端分部积分 (1)][boundary]、05 [法向移动 (3)][normal]、[贴壁振幅 (1)–(2)][wall]、[平方稿 (5)、(7)–(9)][second]及全部候选输入。以下常数不依赖切线和任意有界开面矩形有限并 $D$。有
$$
                       \boxed{\qquad l_D\asymp q_D .\qquad}         \tag{1}
$$
进一步有一个双位置的正测度比较。它也给出 (1) 的另一方向证明，不需先用[统一上盖 (5)](bound.md)。

## 正高度

对只读有界面片、属于[递增闭锥](cone.md)的 $G$，有正 Radon 测度 $\mu_G(dx\,dt\,dy)$，其中 $x,y\in\mathbb R^2,\ t>0$。按 $L_w$ 为[分离通量稿](aperture.md)的正号约定，$u_F=E[F\mid\xi]$，则
$$
 \begin{split}
      \int \phi(x,t)w(y)\,\mu_G(dx\,dt\,dy)
                   &=E[G L_w u_{X(\phi)}],\\
      \int_{\mathbb R^2_y}\mu_G(dx\,dt\,dy)
                   &=-\partial_t E[X(x,t)G]\,dx\,dt .
 \end{split}                                                        \tag{2}
$$
$\phi,w$ 为光滑紧支实窗，第二位置 $y$ 在读区闭包内。$\mu_G$ 不给 $x=y$ 质量。

写 $\mu_D=\mu_{a_D}$，$s=|x-y|_\infty$。在 $s>0$ 上有测度比较
$$
 \boxed{\begin{aligned}
   \mu_D(dx\,dt\,dy)&\asymp t\,\nu_D(dx\,dy)\,dt &&(0<t\le s),\\
   \mu_D(dx\,dt\,dy)&\le C s (s/t)^p\frac{g(t)}{g(s)}
                                  \nu_D(dx\,dy)\,dt &&(t>s),
 \end{aligned}}                                                     \tag{3}
$$
其中 $p=1+\kappa>1$ 为[严格壁臂][arm]的指数。因而
$$
  \boxed{\quad
     P_D(dx\,dy):=\int_0^\infty\mu_D(dx\,dt\,dy)
                \asymp |x-y|^2\nu_D(dx\,dy),
       \qquad P_D(dx\,\mathbb R^2)=q_D(x)\,dx .
        \quad}                                                      \tag{4}
$$
本页 $P_D$ 是测度，不用这个记号表条件期望。确实，(3) 直接积分给比较。对 (2) 第二式用非负光滑面窗测试，$t\downarrow0$ 按面迹的二次连续性，$t\to\infty$ 按[磁点插入][point]的 $C g(t) E|G|$ 上盖。于是 (4) 成立。对照[位置矩 (2)](../screen/moment.md)即得 (1)。尤其在 $x\in D$ 时 $P_D$ 分解到第一位置给出概率测度，在第二位置支于 $\overline D$。目前未证在每条切线上两份配对成固定比例。

## 正性、来源与无对角质量

先取 $G=\Psi(\xi(f_1),\ldots,\xi(f_k))$ 为递增光滑柱，所有 $f_j\ge0$，$\Psi$ 及各阶导数有界，置 $B_G(y)=\sum_j f_j(y)\partial_j\Psi\ge0$。记 $A_b^y$ 为 [03 点标记][mark]的概率磁窗，中心高度 $b/2$，宽 $b/16$，除以 $g(b)$。取 $\Gamma_\xi$ 为给定整面后的上半空间协方差。对 $F=X(\phi)$，
$$
       E[G L_w u_F]
        =\lim_{b\downarrow0}\frac{g(b)}b
                    \int w(y) E[B_G(y)\Gamma_\xi(A_b^y,F)]\,dy .    \tag{5}
$$
事实上 [03 单端分部积分 (1)][boundary]在多项式上给 $a_1 E\int w B_G D_yF\,dM_1$。[曲线 (2)][curve]和 $g(b)E b_b(y)/b\to a_1$ 给 (5)，其中 $b_b(y)=\Gamma_\xi(A_b^y,A_1^y)$。后一个极限直接由镜像二点差，因窗关于其中心对称。多项式到一般柱函数，可先在 $G$ 与各 $\partial_j G$ 的通常二次范数下同时逼近。先作光滑截断，再作 Fourier 积分和有限阶指数展开，后者由面磁窗的指数矩成立。在积分了 $w f_j$ 的 (5) 右侧，各 $\partial_j\Psi$ 的乘子在二次空间收敛，故可取上述逼近。固定正高度的磁窗可用[分离壳代表][point]，$L_w u_F$ 为[边界通量 (1)–(2)][flux]的二次向量。

(5) 右边在 $\phi,w\ge0$ 时非负。先在格上按整面条件 FKG，再按[整面强收敛][sharp]传到任意固定 $b$。正双线性泛函在每个紧矩形上由两枚光滑包络控制，故给唯一的正测度。具体可用两个坐标上非负的光滑单位分解，对连续函数分别采样逼近。在 $G$ 作递增柱的二次逼近时，同一包络的总上盖由左边二次连续性给出，故极限唯一。支撑声明亦随之成立。宽度 $b$ 不需与格距同时取极限。

取 $w$ 在包含读区的方片上恒为一。由[法向移动 (3)][normal]取这一张方片，共同平移该片，等于反向移动磁窗，得 (2) 第二式。先对有界 $G$，再以二次逼近传递，用[磁点插入][point]控制右边。若正高度 $(x,t)$ 限在半宽 $t_0/8$、中心高度 $t_0$ 的同一个小盒，则对任意 $w\ge0$，(2) 第一式在该盒内的所有概率窗 $\phi$ 之间双向可比，常数统一。确实 (5) 中，格上 $A_b^y$ 离该盒有正距，小盒内的协方差用 [05 中转 (2)][relay]的有限步链，之后求和并取上述极限。因此在每一这样的开盒 $U$，
$$
             \mu_G(dx\,dt\,dy)\le
               \frac{C}{|U|}\,dx\,dt\,\mu_G(U,dy).
$$
这里可先只测 $U$ 的紧支正窗，比较窗趋向 $U$ 上的均匀窗。按乘积测度，$x=y$ 无质量，再作可数覆盖。

## 在第一位置留孔

固定 $r>0,z\in\mathbb R^2$，取位置块
$$
 I=Q_{r/32}(z),\qquad J=\{y:3r/4<|y-z|_\infty<3r\}.
$$
暂设 $G$ 可由只读 $Q_{r/4}(z)$ 外资料的递增光滑柱逼近。取一枚固定形状的非负光滑概率体窗 $\Phi_r$，支在 $(z,r)$ 旁半宽 $r/32$ 的盒中，置
$$
                     \lambda_G(dy)=\int\Phi_r(x,t)\mu_G(dx\,dt\,dy).
$$
在 $I\times (0,\infty)\times J$ 有
$$
 \begin{aligned}
   \mu_G(dx\,dt\,dy)&\asymp (t/r)\,dx\,dt\,\lambda_G(dy)
                                                  &&(0<t\le 4r),\\
   \mu_G(dx\,dt\,dy)&\le C (r/t)^p[g(t)/g(r)]\,dx\,dt\,\lambda_G(dy)
                                                  &&(t>4r).
 \end{aligned}                                                       \tag{6}
$$
证明时先取光滑递增柱，$B_G(y)$ 不读孔内。比较 (5) 中的磁窗 $\phi$ 和 $\Phi_r$，只须取非负概率窗，$\phi$ 紧支在第一位置块内任一高度小档 $t\asymp t_0$，可将每档分到宽度 $t_0/32$。然后作非负分割。固定 $b\ll\min(r,t_0)$，格极限在高度趋零前进行。

下面均在原格上用同一磁单位，位置按物理长度取整。令 $U_b(y)$ 是 $A_b^y$ 在给定整个底面时对半宽 $c r$ 的半盒侧顶壁的预测振幅，$c$ 为小固定正数。它只读 $Q_{2cr}(y)$ 内底面。对 $\Phi_r$ 上各点使用[贴壁振幅 (1)][wall]及清洁内点 Harnack，
$$
            \Gamma_\xi(A_b^y,X(\Phi_r))\asymp g^{(n)}(r) U_b(y)
$$
逐图样成立。$n$ 为单位长度的格数，$g^{(n)}(r)=g_{\lfloor nr\rfloor}/g_n\to g(r)$。此处及以下可先取各小窗内的单站振幅再作非负平均，因全正与全负壁对所有站同时给极值。若 $t_0$ 与 $r$ 比例在固定正紧集内，同理即得第一行。

若 $t_0\ll r$，另以 $U_\phi$ 表 $\phi$ 各点对自身水平中心半宽 $c r$ 的侧顶壁预测振幅的正权平均。取 $c$ 足够小，使 $U_\phi$ 只读 $Q_{r/8}(z)$ 内资料，且 $t_0<c r/8$。由 [05 平方稿末段的两端比较][second]，
$$
          \Gamma_\xi(A_b^y,X(\phi))\asymp U_b(y) U_\phi .
$$
此处是逐图样比较，来自两端不交的侧顶壁和共同清洁中转点。故由[分离记录相对密度][mix]，
$$
 E[B_G(y)\Gamma_\xi(A_b^y,X(\phi))]
           \asymp E[B_G(y)U_b(y)]\,E U_\phi .
$$
因第一因子所读资料避开 $Q_{r/4}(z)$，没有要求它本身有确定下界。并有
$$
         E U_\phi\asymp
            E\Gamma_\xi(X(\phi),X(\Phi_r))/g^{(n)}(r)
                      \asymp (t_0/r)g(r) .
$$
末项双向界用于每档固定后充分细的格。先以[整面强收敛][sharp]取极限，镜像差是上下两个二点核之差。径向导数 $-K'(s)\asymp K(s)/s$ 由[平方标定稿末节][square]，给所需量级。故 (6) 第一行成立，不要求原格的镜像差对任意格点高度已有同样下盖。

若 $t_0>4r$，在 $A_b^y$ 端先投到上述侧顶壁，在 $\phi$ 端投到其高度固定小倍的清洁盒壁，振幅分别至多 $U_b(y)$ 与 $C g^{(n)}(t_0)$。两组壁记录的相对密度偏差至多 $C(r/t_0)^p$，用[严格自由壁臂][arm]和[共同场赔率][odds]，固定有限倍径时只用振幅乘积。得第二行。对 $y$ 积分后，固定 $b$ 的全部比较由整面强收敛传递，再按 (5) 及递增柱二次极限即证 (6)。

## 接回零高度

在 $I\times J$ 上还有
$$
                         \nu_G(dx\,dy)\asymp r^{-1}dx\,\lambda_G(dy).
                                                                    \tag{7}
$$
确实先取 $f$ 紧支在 $I$、$w$ 紧支在 $J$，均非负。在 (2) 用
$$
           X(\phi)=\frac{2g(h)}h\int f(x)A_h^x\,dx
$$
对应的光滑体窗。当 $h$ 充分小时仍在 (6) 第一行范围，且 $\int t\phi(x,t)\,dx\,dt=\int f$。故 (6) 的两侧在 $h\downarrow0$ 保留同一常数。按[分离通量 (1)](aperture.md)，左侧恰趋于 $\int f(x)w(y)\nu_G(dx\,dy)$，得 (7)。

最后取一般 $D$ 和 $D'=D\setminus\overline{Q_{r/4}(z)}$。$a_{D'}$ 满足 (6) 的逼近前提，用[真面递增锥](cone.md)，其证明也适用于矩形有限并，因片迹收敛适用且光滑窗可在内部穷尽。也可在较大方片先给白报告并只保留 $D'$ 上的报告，按原证明平滑。由[统一上盖 (4)](bound.md)的两份递增差，在 $y\in J$ 上有
$$
               \mu_D\asymp\mu_{D'},\qquad\nu_D\asymp\nu_{D'} .
$$
前式用 (2)，所补两份内区读数在 $J$ 无来源。后式即[统一上盖 (3)](bound.md)。故 $G=a_D$ 仍满足 (6)–(7)。取二幂 $r$ 与可数网格中心，覆盖 $x\ne y$，由 $|x-y|_\infty\asymp r$ 得 (3)。所有比较都可先在正窗乘积上进行，再用唯一的正测度推至 Borel 集。

[mark]: ../../20261211-ising-c4-03-even-channel/mark.md
[curve]: ../../20261211-ising-c4-03-even-channel/curve.md
[boundary]: ../../20261211-ising-c4-03-even-channel/boundary.md
[normal]: ../../20261211-ising-c4-05/energy/normal.md
[wall]: ../../20261211-ising-c4-05/wall.md
[second]: ../../20261211-ising-c4-05/second.md
[arm]: ../../20261211-conformal-locality/surface/arm.md
[point]: ../../20261211-conformal-locality/local/point.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[relay]: ../../20261211-ising-c4-05/relay.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[square]: ../../20261211-ising-c4-05/energy/square.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
