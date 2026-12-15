# 一个固定的自洽过线值足以选择全场

在[题定模型](../../../problem.md)上，取[反向定标 (1)](feedback.md)的常数 $c>0$，固定后不再改变。对 $f\in\mathcal P=C_c^\infty(\mathbb R^3)_+\setminus\{0\}$ 置
$$
       \rho_{R,z}(f)=R^{-3} f(z/R),\qquad
       \theta_R(f)=\Theta_c(\rho_R(f)).
$$
以这个位置剖面乘公共强度 $1/b$，解同一张原格在有限支撑非负场下的方程
$$
      h_z=\frac{\rho_{R,z}(f)}{b}\langle\sigma_z\rangle_h .
$$
取从全磁化一开始迭代得到的最大解。$\theta_R(f)$ 是使 $P(h)-\tfrac12\sum h_z\langle\sigma_z\rangle_h=c$ 的唯一 $b>0$。这里 $P(h)=\log E_0 e^{\sum h_z\sigma_z}$，不需要任何零场方差作为实验输入。该单位有磁化**平方**的量纲。

## 主结论

对任意 $p\in\mathcal P$，有
$$
 \boxed{\quad
 \mathrm C \quad\Longleftrightarrow\quad
 \forall f\in\mathcal P,\quad
   \lim_{R\to\infty}\frac{\theta_R(f)}{\theta_R(p)}\ \text{存在}.
 \quad}                                                           \tag{1}
$$
成立时 $M_{1/R}/\sqrt{\theta_R(p)}$ 依律与全部混合矩收敛到非零场。若另有 $R^{2\Delta}\theta_R(p)$ 收敛到有限正数，则得到该指数的纯幂收敛，反之亦然。

以下仅用[原格矩界与紧性](absolute.md)、MMS、$c_1 R\le\chi_R\le C_1 R^2$ 和基本铁磁不等式。特别地，涉及越来越细的试探窗的取上确界，不能只凭场的弱收敛交换极限。下面先在 (1) 任一侧假设下排除局部协方差算子的集中。

## 单位比较与紧算子

由[反向定标 (7)](feedback.md)，
$$
        \theta_R(f)\asymp_f \chi_R/R^3\asymp_f Z_{1/R}(f)^2.         \tag{2}
$$
第一步对 $\sqrt{\rho}\,G\sqrt{\rho}$ 用格盒行和上盖，对窗的正平台内盒用常向量下盖。固定倍率的盒易感率可比由盒平移铺盖得到。下文令 $b_R^2=\theta_R(p)$ 或 $Z_{1/R}(p)^2$，只要求 $b_R^2\asymp\chi_R/R^3$。

假设 (1) 右端时，$\theta_R(D_b p)=\theta_{bR}(p)$ 给出 $\theta_{bR}(p)/\theta_R(p)$ 的极限。它正、乘法、在紧正区间上下有界，故等于 $b^{-\alpha}$。假设 C 时，同一论证用 $Z_{1/R}(p)^2$ 和换格距公式。任一情形沿二幂取对数平均，由 (2) 与易感率绝对界得 $1\le\alpha\le2$。因此
$$
       \lim_{\delta\downarrow0}\limsup_{R\to\infty}
                     \frac{\chi_{\delta R}}{\chi_R}=0 .             \tag{3}
$$
事实上对每个固定 $\delta$ 由 (2) 对同一窗在 $\delta R,R$ 使用同一比较常数，上极限至多 $C\delta^{3-\alpha}$。没有把两个不同的绝对幂界相除。

给定 $M_{1/R}/b_R\Rightarrow T$ 的子列。在固定有界盒 $D$ 上用格胞积分实现读数
$$
       T_R(g)=b_R^{-1}\int_D g(x)\sigma_{\lfloor Rx\rfloor}\,dx .
$$
光滑紧支窗与格点读数的二范数差趋零。对 $g$ 在 $L^2(D)$ 中的有界集，行和给 $ET_R(g)^2\le C_D\|g\|_2^2$。令 $C_R$ 表协方差积分算子。沿当前子列 $C_R$ 在算子范数收敛到紧算子。为证之，先截掉 $|x-y|_\infty<\delta$，该部分的行和上盖为 $C\chi_{2\delta R}/\chi_R$。在补集上核由 MMS 一致有界，且有 $L^2$ 相对紧性。具体地在六维盒内将每一坐标 $x_i,y_i$ 分开，看
$$
 b_R^{-2}G(\lfloor Rx\rfloor-\lfloor Ry\rfloor)
              \mathbf1_{\{|x-y|_\infty\ge\delta\}} .
$$
固定其余坐标时，单线由常数段和至多固定个数的单调段组成，因 $G$ 对每个坐标的绝对值非增。故各方向平移的 $L^1$ 模至多 $C_\delta$ 乘平移步长，统一有界又给 $L^2$ 平移连续性。用固定小盒均值逼近即得所称相对紧性。由 (3) 去截断，光滑测试的矩收敛确定唯一算子极限。$T$ 同样延拓到 $L^2(D)$ 上的二次均值读数。

若 $g_R\rightharpoonup g$ 于 $L^2(D)$，则
$$
                  E|T_R(g_R)-T_R(g)|^2\longrightarrow0 .          \tag{4}
$$
这由紧算子把弱收敛列送到强收敛列得到。对这种移动窗还有一切固定实指数矩的传递，因 $|g_R|$ 的二次型一致有界，配对上盖适用。

## 上确界的传递

记 $K_U(t)=\log E e^{tU}$。对任意正窗读数，GHS 使 $K_U(t)/t^2$ 在正半轴非增。因此在 $\mathcal N_c^2$ 里只保留 $0<t\le M$，误差至多 $2c/M^2$，因为 $t>M$ 时的值至多为 $2K_U(M)/M^2$。这对全部正窗一致。方差一致有界时，靠近零的区间由 $-2c/t^2$ 一致排除，取上确界时可另添零。于是 (4) 的弱收敛移动正窗也有 $\mathcal N_c$ 收敛。这一步避免将实参数趋无穷的极限与格距极限交换。

由[有限对偶 (2)](feedback.md) 得
$$
 \lim_{R\to\infty}\theta_R(f)/b_R^2
   =\Theta_T(f):=
      \sup_{u\ge0,\ \|u\|_{L^2(D)}\le1}\mathcal N_c(T(\sqrt f\,u))^2.   \tag{5}
$$
这里 $D$ 可取包含支撑的任一稍大盒，$f$ 也可取连续非负紧支窗。确实把格点向量写成逐胞常数的 $u$，以 $f(\lfloor Rx\rfloor/R)$ 代 $f$，格胞体积正给 $R^{-3}$。固定 $u$ 的胞均值给下界。上界取近极值 $u_R$ 的弱收敛子列，$\sqrt{f(\lfloor R\cdot\rfloor/R)}u_R$ 也弱收敛，应用 (4)。$\Theta_T$ 对固定盒内窗的一致范数连续，由 (7) 号[三角不等式和二阶上盖](feedback.md#与方差的距离)即可见。故 C 给 (1) 右端，且可在右端将所有被测窗延拓到连续非负紧支窗。

## 不需要假定极限场没有高斯分量

对 $g\in\mathcal P$，有反向公式
$$
  \mathcal N_c(T(g))^2
       =\inf_{f\ge0}\Theta_T(f)\int g^2/f .                        \tag{6}
$$
下确界取在连续紧支非负 $f$ 上。第一方向由 (5) 直接取 $u$ 正比于 $g/\sqrt f$。反方向先令 $U=T(g)$，$K=K_U$，取 $t>0$ 使 $d(t)=K(t)-tK'(t)/2\le c$。$d$ 从零起步且非减，由 GHS 得 $K'(t)\ge tK''(t)$。

在 $T_R$ 上给格胞均值的 $g$ 施加对应 $t T_R(g)$ 的场。每站的倾斜磁化除以 $b_R$ 定义逐胞常数 $m_R(x)$。在固定盒一致有界，且相隔整数格位移 $k$ 的两点读数差至多 $C_{t,g,D}|k|/R$（只需 $|k|\le C_D R$）。确实将站点移回同处，用 GHS 沿两张平移正场间的线段把磁化差上盖为零场二点乘场差的卷积。窗的平移差为 $O_g(|k|/R)$，行和除以 $R^3 b_R^2$ 有界。与零场比较同样给一致上盖。再取子列得连续非负极限 $m_t$，满足 $\int m_t g=K'(t)$。

取 $f=tg/(m_t+\epsilon)$，$\epsilon>0$。对每个非负连续有界 $u$ 用有限图[平方坐标支撑式 (4)](feedback.md#两个互为对偶的磁化单位)，原场为 $tT_R(g)$，比较场为 $T_R(\sqrt f\,u)$。在窗为零的胞内两者均为零。取极限得
$$
 \log E e^{T(\sqrt f\,u)}
   \le d(t)+\tfrac12\int \frac{m_t}{m_t+\epsilon}u^2
   \le c+\tfrac12\int u^2 .
$$
具体地，每胞的二次商用 Cauchy–Schwarz 以上盖
$(\operatorname{avg}_{\rm cell}\sqrt f u)^2/\operatorname{avg}_{\rm cell}g
\le t\operatorname{avg}_{\rm cell}(u^2/(m_t+\epsilon))$，故在 $g$ 的边缘没有小分母问题。由二次均值逼近可用任意非负 $u\in L^2$，于是 $\Theta_T(f)\le1$。将这个 $f$ 代回 (6) 再送 $\epsilon\downarrow0$，得右端至多 $K'(t)/t$。

若 $d(t)=c$ 有解，取该解即给 (6)，因为 $2(K(t)-c)/t^2$ 在此取最大值。若始终 $d(t)<c$，则让 $t\to\infty$，两种读数差 $2(c-d(t))/t^2$ 消失，仍得到 (6)。后者覆盖高斯情形。

## 一列小水平方能确定整条射线

现在假定 (1) 右端，取 $b_R=\sqrt{\theta_R(p)}$。任意两枚切线 $T,S$ 在各窗的 $\Theta$ 一致，故 (6) 给全部正窗的 $\mathcal N_c$ 一致。用[绝对矩稿的稀疏副本](absolute.md#从一个绝对矩泛函恢复场律)构造同一窗的任意固定 $k$ 份渐近独立平移。这里大盒方差所需的衰减来自 (2) 及 $\theta_{LR}(p)/\theta_R(p)\to L^{-\alpha}$。在整个 $k$ 固定的步骤中二阶矩一致有界，因而可按 (5) 前的截断论证传递 $\mathcal N_c$。由[独立副本 (8)](feedback.md#与方差的距离)，若 $U=T(g),V=S(g)$，
$$
                   \mathcal N_{c/k}(U)=\mathcal N_{c/k}(V)
                          \qquad (k=1,2,\ldots).                    \tag{7}
$$

送 $k\to\infty$ 得相同方差，因为 $2K_U(t)/t^2$ 在零处取上确界。若某变量为高斯，则其所有正水平都读出这个方差。非高斯时 $K_U$ 在零点实解析，$2K_U(t)/t^2$ 严格低于它在零点的值于所有 $t>0$，由单调性及解析性得之。每个正水平在排除零附近后给严格更小的值。故高斯分支已经区分。

设二者都非高斯。$d_U(t)=K_U(t)-tK_U'(t)/2$ 在零点有某个有限偶阶首项 $a t^{2j}$，$j\ge2,a>0$。小水平 $y>0$ 有唯一小正根 $t_U(y)$ 满足 $d_U(t_U)=y$，并且它是 $y^{1/(2j)}$ 的解析函数，因为 $d_U(t)^{1/(2j)}$ 的正支在零有正导数。于是
$$
        L_U(y)=\mathcal N_y(U)^2=K_U'(t_U(y))/t_U(y)
$$
也有收敛的分数幂级数。两变量取公共分母后由 (7) 和解析唯一性得 $L_U(y)=L_V(y)$ 在零附近正段成立。包络导数 $L_U'(y)=-2/t_U(y)^2$ 给相同极值点，再由 $K_U(t_U)=y+t_U^2 L_U(y)/2$ 恢复零附近的对数母函数。因此 $U,V$ 同律。混合矩极化给全场同律，按[单位比较](absolute.md#格点输入与紧性)得 C 及纯幂结论。

这个反演表明可直接研究同一临界格上的正反馈强度。它保留增键序；要解决 C，仍须控制改变窗口宽度时不同过线值的相对移动。
