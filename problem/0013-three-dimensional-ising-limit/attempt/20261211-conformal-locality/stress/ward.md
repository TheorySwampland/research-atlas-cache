# 不假定尺度协变的平移 Ward 公式

沿用[单元稿](cell.md)的 $\Theta,T$。固定任一实际欧氏磁场切线 $X$。写 $g(r)=\sqrt{E X(0)X(r e_1)}$，表示分离二点核的平方根。对全部 $0<r\le s$，
$$
       c(r/s)^\gamma\le g(s)/g(r)\le C(r/s)^\alpha,\qquad
                       1/2<\alpha<\gamma<3/4 .                      \tag{1}
$$
给定 $0<r\le1$，令
$$
 X_{[r]}(u)=X(ru)/g(r),\qquad
 Y_r=X+r^{3/2}g(r) W,\qquad
 T_r(z)=T_{\Delta_0,X_{[r]}}(z/r),\qquad
                       \Theta_r=\operatorname{tr}T_r.
$$
$W$ 是空间白噪声。张量的输入使用 $Y_r(ru)/g(r)$，其噪声 $r^{3/2}W(r\,\cdot)$ 正是标准白噪。$\Delta_0$ 是任意固定实数，用来指定场的局部单位。

## 结论

$v$ 为光滑紧支实向量场。记 $\lambda_v=\operatorname{div}v/3$，$e(v)=(\nabla v+\nabla v^\top)/2$，$e^0(v)=e(v)-\lambda_v I$。令
$$
   \mathcal A_v f=-\operatorname{div}(fv)+\Delta_0\lambda_v f,
   \qquad \mathcal W_X(v,f)=-E[\sin X(f)\,X(\mathcal A_v f)].
$$
则对任意光滑紧支实 $f$，
$$
 \boxed{
 \begin{aligned}
 \mathcal W_X(v,f)
   &= r^{-3}\int E\left[\cos Y_r(f)\,
            \big(T_r(z):e^0(v)(z)+\lambda_v(z)\Theta_r(z)\big)\right]d^3z\\
   &\hspace{1.3em} +O_{f,v,\Delta_0}(r^\eta),
 \qquad
   0<\eta<\min(2\alpha-1,1-\gamma).
 \end{aligned}}                                                     \tag{2}
$$
$T_r$ 的两部分在有限观测长度定义。式 (2) 是对张量和形变的配对收敛，未要求各部分分别有无截断随机场极限。对无散度的 $v$ 只需无迹部分。若 $v$ 在若干互相分离的测试窗附近分别恒为指定平移，$\lambda_v$ 在窗内为零，右端给出这些接触的总平移响应。若 $X$ 尺度协变、$\Delta_0$ 取对应维数，则任何 $v$ 的迹项都精确为零。

## 近远区域的基本估计

对中心化、翻号偶、半径 $h\le1$ 的局部函数 $Z$，其输入为 $X,W$，先设 $h\ge r$。由[相对混合](../field/base.md)和局部二点积分，
$$
 \begin{aligned}
 |E[Z\cos Y_r(f)]|
      &\lesssim_f \|Z\|_2 h^{2\alpha},\\
 |E[Z\cos Y_r(f)]|
      &\lesssim_{f,\eta}\|Z\|_2 h^{2+\eta}
                 \quad\text{若 $Z$ 对一张过中心的坐标镜为奇}.
 \end{aligned}                                                      \tag{3}
$$
只需中心留在有界区域。确实，在半径 $u\ge h$ 的有界小窗内，
$$
    \|Y_r({\bf1}_{B_u} f)\|_2\le C_f [u^3g(u)+r^{3/2}g(r)u^{3/2}]
                               \lesssim_f u^{3-\gamma}.
$$
像[共形求和稿 (14)](../ward/sum.md)一样，按二幂距离从远处逐层加窗。余弦增量有相同二阶上盖，乘以 $(h/u)^{2\alpha}$ 或 $(h/u)^{1+2\alpha}$ 后求和即可；最内层用 Cauchy。对具有[单元稿 (2)](cell.md)式逼近的观测，取半径 $2^j$ 的截断相减，物理半径为 $2^jr$，二次范数任意幂可和。于是同样得到 (3)，将 $h$ 取为 $r$。截断的奇性由相同的中心和反射对称域保持。若只知道关于中心反演为奇，则分解为三个坐标反射群的八个字符，每个非零项至少在一面为奇。

## 二阶 Taylor 项与误差

用[单元稿 (4)](cell.md)于 $X_{[r]}$。真尺度形变 $(x+t v(x),1+t\Delta_0\lambda_v(x))$ 在 $r$ 单位下的速度和乘数分别为 $v(ru)/r$ 和 $\Delta_0\lambda_v(ru)$。观测量取 $\cos Y_r(f)$，故左端精确等于
$$
         \exp\!\big(-r^3g(r)^2\|f\|_2^2/2\big)\mathcal W_X(v,f).
$$
右端把中心 $z/r$ 移到零，写单元坐标为 $u$。展开得
$$
 \begin{aligned}
    r^{-1}v(z+r u)&=r^{-1}v(z)+\nabla v(z)u
                  +\tfrac r2 D^2v(z)[u,u]+R_v(u),\\
   \Delta_0\lambda_v(z+r u)&=\Delta_0\lambda_v(z)
                +r\Delta_0\nabla\lambda_v(z)\cdot u+R_a(u).
 \end{aligned}
$$
$|R_v|+|\nabla_u R_v|+|R_a|\lesssim_v r^2(1+|u|)^3$，常数允许依赖 $\Delta_0$。常数速度和平移的一阶反对称部分消失。剩余的一阶仿射项与常数乘数恰给 $T_r:e(v)$。二次速度与一次乘数在中心反演时变号（速度本身作为向量也变号），由 (3) 第二行，先除去显式 $r$ 后单元配对为 $O(r^{2+\eta})$。余项由 (3) 第一行及单元稿的多项式加权界，费用为 $O(r^{2+2\alpha})$。在包含支撑及固定余量的区域内积分，乘回 $r^{-3}$ 得到 $O(r^\eta)$。中心在更远处时，无 Taylor 主项，直接对原速度与乘数使用[单元稿 (3)](cell.md)的远尾，取任意大幂后对全部位置积分，仍为 $O(r^\eta)$。左边确定因子为 $1+O(r^{3-2\gamma})$，故证。

## 隔开形变区与测试窗

若 $e(v)$ 的支撑同 $\operatorname{supp} f$ 有正距，可把 (2) 右端的余弦换成 $\cos X(f)$。对各单元先截断在小于两支撑距离一半的物理半径，代价为任意幂；独立噪声积分随后给出同左端完全相同的指数因子。最后可把张量也就 $W$ 条件平均，得到只读物理磁场的局部观测。保留截断在半径 $r^{1-\delta}$ 亦可，$\delta>0$ 取任意固定小常数。由此若 $v$ 是无散度、在各探针邻域作刚性平移或旋转，原几何切口上的形变积分只用远离探针且仅依赖本层场的对称无迹张量。
