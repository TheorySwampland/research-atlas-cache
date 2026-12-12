# 远隔两窗的反向转动谱差必有双极点代价

固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。下文依赖[反向转动谱 (1)–(3)](split.md)、10 端[对数积分远距式 (3)](../../../20261211-ising-c4-10-replica-coupling/tilt/identify.md)、[射线表示 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md)、t16y [远端严格 Rayleigh 界 (1)](../../../20261211-scale-rigidity/zero/remote.md)。最后一步在[碰合稿](resonance.md)中，另用共同首根恢复、分离平移解析和远隔混合。均为条件推导。

## 结论

$X,Y$ 为固定高斯体窗方差一的实际磁切线。$K_Z(R)$ 是切线 $Z$ 的轴二点。$f,g$ 为任意非零光滑紧支非负体窗。令 $g_R=\tau_{R e_1}g$，置
$$
   \delta_R=\rho_{X;f,g_R}-\rho_{Y;f,g_R},\qquad
   k_R=K_X(R)+K_Y(R),\qquad
   V_R=\int_0^\infty \frac{|d\delta_R(u)|}{(1+u)^3}.
$$
若 $X\ne Y$，则
$$
 \boxed{\qquad \text{存在固定的 }f,g,\quad
                       \lim_{R\to\infty} V_R/k_R=+\infty .
       \qquad}                                                     \tag{1}
$$
两种符号的加权质量各自除以 $k_R$ 也都趋无穷。在 (1) 里可把 $f,g$ 限于概率窗，按[谱的换元 (4)](split.md)仅更改固定比例。下文先证明在任意固定 $R_j\to\infty$ 上 $K_X(R_j)/k_{R_j}\to\theta$ 时，若每对 $f,g$ 可沿自选子列保持 $V_{R_j}/k_{R_j}$ 有界，则有同律。末节再核对 (1) 的全尾量词。

因此，若任意两条切线间，每对远隔窗至少沿一列有谱的同向比较，且所用 $K$ 比有共同聚值，就能得到 C。此处允许方向随两场、窗和距离改变。甚至只要在一个公共序列的各子列上逐窗有进一步的有序子列即可。原格选择仍待证。

## 正实轴上的有限差分

定义
$$
   D_{Z,R}(t)= E_Z(f+t g_R)-E_Z(f)-E_Z(t g),\qquad
   q_{Z,f}(s)=Q_Z(s f).
$$
由[远隔积分式](../../../20261211-ising-c4-10-replica-coupling/tilt/identify.md#远隔两份窗)在体窗上的相同证明，
$$
 \frac{D_{Z,R}(t)}{K_Z(R)}
   \longrightarrow
   W_{Z;f,g}(t)=\int_0^\infty
     q_{Z,f}(s) q_{Z,g}(ts)[q_{Z,f}(s)+q_{Z,g}(ts)]\frac{ds}{s^2}
                          \quad(t>0).                              \tag{2}
$$
实轴紧区间上一致有界用同稿两团上盖。由 (1) 所引谱公式，
$$
    (D_{X,R}-D_{Y,R})''(t)=\int_0^\infty (t+u)^{-3}\,d\delta_R(u).
$$
暂取上述公共序列，在固定窗对上沿进一步子列有 $V_R/k_R$ 有界。在 $[0,\infty]$ 上取 $(1+u)^{-3}\delta_R/k_R$ 的有限有号弱极限 $m$。令 $W=\theta W_{X;f,g}-(1-\theta)W_{Y;f,g}$，得到
$$
                    W''(t)=\int\frac{(1+u)^3}{(t+u)^3}\,dm(u).
                                                                    \tag{3}
$$
可先用实正轴上的分布微分，不需要远距余项的导数。这一式的两次原函数在割面 $\Omega=\mathbb C\setminus(-\infty,0]$ 上全纯。取在一处消去仿射项的核，便是
$$
     W(t)-W(1)-(t-1)W'(1)
                   =\frac{(t-1)^2}2\int \frac{1+u}{t+u}\,dm(u).
$$
特别在任一 $c>0$ 处，
$$
                  \lim_{\epsilon\downarrow0}
                         \epsilon^2 W(-c+\mathrm i\epsilon)=0.     \tag{4}
$$
若只知 $\delta_R$ 有序，取 $t=1/2,1,3/2$ 的二阶差分，所得积分权与 $(1+u)^{-3}$ 可比，已能从 (2) 取得上述变差界。

## 对两团谱分别求边界首项

在一枚切线上暂略去 $Z$，使用
$$
       q_f(s)=\sum_i a_i\frac{s}{1+s^2/\alpha_i^2},\qquad
       q_g(s)=\sum_j b_j\frac{s}{1+s^2/\beta_j^2} .
$$
$\alpha_i,\beta_j$ 是相应窗的全部正虚零点的高度，严格递增，无有限聚点，权重严格正，和分别为 $A=\int f,B=\int g$。这来自[射线表示](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md#指数混合)及[远端严格性](../../../20261211-scale-rigidity/zero/remote.md)，后者排除根重合与分子消去。由固定支撑的磁荷上盖，
$$
                  \sum_{\alpha_i\in[l,2l]} a_i\le C_f/l
$$
及 $g$ 的同式，取 $s=l$ 即可。定义
$$
   \mathscr R_{Z;f,g}(c)
       =\sum_{\beta_j/\alpha_i=c}
              \alpha_i^2 a_i b_j (a_i+c b_j), \qquad c>0.
$$
将 (2) 右边从正轴继续到 $\Omega$，则
$$
 \boxed{\quad
    \lim_{\epsilon\downarrow0}
         \epsilon^2 W_{Z;f,g}(-c+\mathrm i\epsilon)
              =\frac{\mathrm i\pi c^3}4\,\mathscr R_{Z;f,g}(c).
       \quad}                                                       \tag{5}
$$
此处双极点只指沿这个方向的二次放大极限。无穷多个根比可以稠密，不断言跨过割线亚纯延拓。

证明。先展开三个因子，在正轴各项非负且和可积。对 $t=|t|e^{\mathrm i\phi}$，$|\phi|<\pi$，把 $s$ 路径转至 $e^{-\mathrm i\phi/2}(0,\infty)$，使 $s,ts$ 的辐角都在开右半平面。有限个有理项的这个积分在 $\Omega$ 全纯，由局部固定路径及转动无留数知之。紧集上每个分母的模都在固定倍内上盖和下盖于正轴相应值。由正轴的可积和得全纯和。

再取 $t=-c+\mathrm i\epsilon$，令 $s=e^{-\mathrm i\phi/2}e^x$。给定三个因子，正轴积分相对 $dx$ 的密度是常数乘
$$
              w(x)= e^{2x}\prod_{\ell=1}^3
                          (1+e^{2(x-x_\ell)})^{-1},
$$
$x_\ell$ 是 $\log\alpha_i$ 或 $\log(\beta_j/|t|)$。其对数导数的模至多四。转角后的每个逆分母相对原值的模至多
$$
          C_c\left(1+\frac{\mathbf1_{|x-x_\ell|\le1}}
                                    {\epsilon+|x-x_\ell|}\right).
$$
在每个长一的整数区间按三次 Hölder，三个括号乘积的积分至多 $C_c\epsilon^{-2}$。该区间的 $w$ 上确界与平均可比，故乘 $\epsilon^2$ 后仍由对应正轴 $t=c$ 时积分的固定倍上盖。若三个 $x_\ell$ 的极限不全相同，每个局部奇点最多有两个因子，相同估计改用二次 Hölder 即付 $O(\epsilon^{-1})$，常数可依这三个给定的根。故只留三者恰好对齐的项。以上给出跨无穷多根求和所需的支配，无需根的间距下盖。

对 $\beta_j=c\alpha_i$，换 $y=s^2/\alpha_i^2$，$z=t^2/c^2$。相应两个积分之和为
$$
 \frac{\alpha_i^2}{2}
 \left[
      t a_i^2 b_j\frac{1-z+z\log z}{(1-z)^2}
    + t^2 a_i b_j^2\frac{z-1-\log z}{(1-z)^2}
 \right].
$$
正轴上两个分数分别是 $(1+y)^{-2}(1+zy)^{-1}$ 和 $(1+y)^{-1}(1+zy)^{-2}$ 的正半轴积分，直接分式积分可得。延拓后应取 $\log z=2\log(t/c)$，从上半平面到 $-c$ 时趋 $2\pi\mathrm i$。两项同号，得 (5)。

## 结论的准确量词

沿有共同二点比极限的序列，只要每对方向能在进一步子列上达到上述有界变差比，由 (4)–(5) 得
$$
          \theta\mathscr R_{X;f,g}(c)
                        =(1-\theta)\mathscr R_{Y;f,g}(c)
               \qquad(f,g,\ c>0).                                 \tag{6}
$$
[碰合稿](resonance.md)证明 (6) 蕴涵 $X=Y$。该结论不要求两份二点在远处可比，$\theta=0,1$ 由严格正的某个原子立即排除。

对于 (1) 本身，若 $X\ne Y$，可取一对窗使两份 $\mathscr R$ 作为 $c$ 的函数**不成正比**。证明见[碰合稿末节](resonance.md#只需一对窗)。于是任何使 $V_R/k_R$ 有界的序列都可取二点比收敛的子列，在此窗上由 (4)–(5) 矛盾。最后将 (2) 中 $1/2,1,3/2$ 三个值作二阶差分，得到一个与 $(1+u)^{-3}$ 双边可比的正权下的有号总质量为 $O(k_R)$。故两侧的变差必须一起超出该阶。这不是不同场之间的真实次序证明。
