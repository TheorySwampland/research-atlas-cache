# 反向旋转读出的圆周导数

本端 ising-c4-02，Lacia。用 [反向混合式](mixed.md) 及其全部候选输入。内积右线性，取同一对推进 Gaussian 测试 $c,x$。本页容许复剖面，$H_f^*=H_{\bar f}$。未假定一阶形式对易子有自伴实现。

## 圆周式

固定 $r>0$，写
$$
     C_r=Q_*-r^2 b,\qquad
     z(y)=\frac{y-ir}{y+ir},\qquad F_m(y)=(y^2+r^2)z(y)^m,
                         \quad m\in\mathbb Z .
$$
于是 $z(\mathbb R)$ 是去掉一点 $1$ 的单位圆。对下列剖面，以
$$
 \begin{aligned}
    \mathcal B_r(f)=&
       \langle C_r c,N H_f x\rangle+
       \langle N H_{\bar f} c,C_r x\rangle\\
       &-\langle C_r c,H_f Nx\rangle-
       \langle H_{\bar f}Nc,C_r x\rangle
 \end{aligned}                                                       \tag{1}
$$
解释 $[C_r,[N,H_f]]$ 的配对。前两项以 $(1+a)^{1/2}$ 与 $(1+a)^{-1/2}$ 配对。则对任意整数 $m,n$，
$$
   \boxed{\quad
     \mathcal B_r(F_m-F_n)
           =2ir\langle c,(m H_{F_m}-n H_{F_n})x\rangle .
       \quad}                                                        \tag{2}
$$
$F_m-F_n$ 在无穷处至多一次增长，(1) 各项都分别有意义。具体地令
$$
   P_m(y)=y^2-2imr y+(1-2m^2)r^2,\qquad f_m=F_m-P_m .
$$
则
$$
  \boxed{\quad \mathcal B_r(f_m)=
       \langle c,(2imr H_{f_m}-4im(m^2-1)r^3 b)x\rangle .\quad}     \tag{3}
$$
更一般地，对单位圆上光滑函数 $h$，若 $h(1)=0$，令 $F(y)=(y^2+r^2)h(z(y))$。有
$$
   \mathcal B_r(F)=2r\langle c,H_{(y^2+r^2)
                                 (\partial_\theta h)(z(y))}x\rangle .
                                                                         \tag{4}
$$
$\partial_\theta h(e^{i\theta})$ 是角度导数。约束 $h(1)=0$ 使 $F$ 减一仿射剖面后为 $O(|y|^{-1})$。这里的反向旋转方向按 [07 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#记号及结论)。

## 紧支和仿射

对 $f\in C_c^\infty$，由 [混合式 (2)](mixed.md#结论) 及 $[N,b]=ik,[k,H_f]=-iH_{f'}$，
$$
        \mathcal B_r(f)=\langle c,H_{\mathcal L_r f} x\rangle,
              \qquad \mathcal L_r f=(y^2+r^2)f'-2yf.               \tag{5}
$$
确实 $[b,[N,H_f]]=-H_{f'}$，这是 (1) 取 $Q_*-r^2b$ 的原因。等式可先在群光滑测试上按 $N$ 弱导数计算，$b$ 与 $H_f$ 强对易，所有单独的 $N H_f$ 项按 (1) 读。仿射 $1,y$ 分别给 $-2H_y,r^2 b-Q_*$，由 $[N,b]=ik$、$[N,G]=iB$、$H_y=G$ 及推进权直接得到。这里 $e^{itG}N e^{-itG}=N+tB-t^2G/2$，与 [07 自旋 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md#半阶估计) 同号。

## 无穷端的一次倒数

若 $f$ 光滑且各固定阶导数为 $O((1+|y|)^{-1-j})$，令 $f_R$ 为其在 $|y|\asymp R$ 的一枚二幂分割，$R\ge1$。证明
$$
         \|(1+a)^{-1/2}N H_{f_R}x\|\le C/R .                       \tag{6}
$$
所需常数只由若干固定阶的上盖决定。先对固定 $R$ 取 [带权旋转导数](mixed.md#带权的旋转导数) 的法向窗宽趋零，以下给出未消失的三项的估计。用 $x$ 或 $(1+b)x$ 均可。为紧凑起见仍写 $x$。

* $H_{f_R}Nx$ 的范数由 $\|f_R\|_\infty=O(R^{-1})$ 控制。
* 写 $l_R'=y f_R'-f_R$，取 $l_R(0)=0$。则 $|l_R'|\le C/R$，$|l_R(y)|\le C y^2/R^2$。特别 $|H_{l_R}|\le C Q/R^2$。由 [跨楔半阶 (3)](../review/domain.md#对截断抛物线使用二重对易子) 的同一型展开，
$$
        \|\sqrt a H_{l_R}x\|^2\le
          \|a x\|\|H_{l_R}^2 x\|+
                      \tfrac12\langle x,H_{(l_R')^2}x\rangle
                \le C/R^2.
$$
    又 $\|H_{l_R}a x\|\le C/R^2$，故 $K_{l_R}=i[a,H_{l_R}]$ 作用在 $x$ 后的 $(1+a)^{-1/2}$ 加权范数为 $O(R^{-1})$。取局部流极限时，$K_{l_R,\delta}$ 的真空远尾弱趋零，见 [分离稿 (6)](disjoint.md#真空向量的远尾)，因为固定 $R$，$l_R'$ 紧支。$x_{0,\delta}$ 可在型中换回 $x$，其平移图收敛及 $K_{l_R}$ 的半阶型界足够。
* 含 $v f_R'T_{vv}$ 的项按 [带权旋转导数](mixed.md#带权的旋转导数) 估计时，在 $W_{1/2}$ 下只付 $C\|f_R'\|_2=O(R^{-3/2})$，因为可先把 $M$ 积分区域扩到整个半轴，再用 $k$ 的 Plancherel。含 $y f_R T_{uv}$ 的远尾在固定 $R$ 时弱趋零，其真空范数一致有界且谱在趋零的正 $b$ 带集中，外侧有界代表强星收敛。故此项不需 $R$ 一致的强尾。

由此在 $W_{1/2}$ 中得到 (6) 的上盖。用 [去掉纵向权](mixed.md#去掉纵向权) 的方法，最后增加 $\|(1+b)^{-1}k H_{f_R} x\|\le C/R$ 即可得到 (6)。反端同理。式中所需 $H_{l_R}^2$ 按共同谱由 $Q^2$ 上盖，相关 Gaussian 域见 [反向谱](shear.md#大横壳)。

于是二幂求和可在 (1) 的四个槽分别取极限。$H_{f_R}$ 普通范数的作用也可和。右侧 $\mathcal L_r f_R$ 逐点相加后有一致常数上盖，由共同谱有界收敛可得 (5) 对此 $f$ 也成立。加上仿射函数时直接用上节结论。

## 取角度坐标

$z'(y)/z(y)=2ir/(y^2+r^2)$，所以 $\mathcal L_r F_m=2imr F_m$。$F_m$ 在无穷端减去 $P_m$ 后为 $O(|y|^{-1})$，各阶导有上节的相应界。直接展开
$$
         \mathcal L_r P_m-2imr P_m=4im(m^2-1)r^3 .
$$
代入 (5) 得 (3)。再对 $F_m-F_n$ 直接用 (5)，得到 (2)。一般光滑 $h$ 在 $z=1$ 用 Taylor 展开取相同两端的仿射主部，余项在 $1/y$ 上光滑且消失，故可用 (5)。微分给 (4)。

**界限。** 这些导数关系只在测试矩阵元上给出，未构造作用于全部圆周读数的酉群。若 $h(1)\ne0$，则 $F$ 含未处理的常系数 $y^2$，将 (4) 直接用于该情形仍无依据。
