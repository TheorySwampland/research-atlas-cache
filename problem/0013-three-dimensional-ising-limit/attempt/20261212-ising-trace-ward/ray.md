# 三条整射线的最近邻键差给出逐尺度正量

Lacia，`ising-trace`。题定临界最近邻零场无限自由态。采用[原格径向守恒 (2)–(4)](sum.md)、[剪切旋转 (7)](rotate.md)、[法向原函数 (1)–(4)](primitive.md)及其候选上游。与[轴向稿 (5)–(8)](axis.md)中一整段对数积分的有号差相比，以下有一项只在**当前尺度**用三条射线、共至多八个固定偏移进行比较。下界带严格余幂，不用回归和任何固定点选择。最后一步到完整 C 才另用[同律选择](area.md)。

## 量与结论

置 $P_i(z)=\sigma_z(\sigma_{z+e_i}+\sigma_{z-e_i})/2$，$J=P_1-P_2$。写 $C(v)=E[J(0)J(v)]$。用正整数 $k$，取
$$
 \begin{aligned}
   U_k&=C(5k e_1),& V_k&=C(5k e_3),& W_k&=C(3k e_1+4k e_2),\\
   L_k&=\frac{625W_k-49 U_k}{576},&
   H_k&=4U_k-V_k+3L_k,\qquad r=5k,\\
   Z_k&=8(V_k-U_k)-\frac{k}{2}(H_{k+1}-H_{k-1}).
 \end{aligned}                                                       \tag{1}
$$
各系数只含有理数，同一 $J$ 不换方向。三条底射线上的三个点到原点距离相同。取 $f(n)=C_{\rm tr}(n,0)$ 为[固定面函数的二点](primitive.md)。对 $s>0$ 用平面正转移的谱延拓 $f(s)=\int_{[0,1]}\lambda^s\,d\mu(\lambda)$。存在 $\epsilon>0$，使
$$
 \boxed{\quad
   \frac{Z_k}{l_D^2}
      = f(r)-r f'(r)+3\int_1^\infty t^2 f(rt)\,dt
                           +O(r^{-6-\epsilon}) .
      \quad}                                                         \tag{2}
$$
$l_D$ 为[固定定标 (1)](unit.md)的常数，实施 (1) 无需知道它。三项均非负。有
$$
    l_D^2 f(5k)-Ck^{-6-\epsilon}\le Z_k\le Ck^{-6},\qquad
        k^6 Z_k\longrightarrow0\quad\Longleftrightarrow\quad
               n^6 f(n)\longrightarrow0.                            \tag{3}
$$
只证 $\limsup_k k^6Z_k\le0$ 也足够。若有 $Z_k\le0$ 最终成立，则已够纯幂与 #13，由 (3) 的余幂、单调和[速率判据](area.md)。没有证明这个方向。

## 三投影

固定轴向 $m$，$\Pi_m=I-mm^{\mathsf T}$。按[轴向稿 (3) 前](axis.md)写三个旋转投影及相应径向本征值 $q_0,q_1,q_2$。在本页先用[原格径向稿 (2)–(3)](sum.md)中的插值和共同转动平均。模板 $J$ 对应 $-l_D E$，$E=e_1e_1^{\mathsf T}-e_2e_2^{\mathsf T}$。其三投影的模平方依次为
$$
    \tfrac32(m^{\mathsf T}Em)^2,\qquad
    2|\Pi_m E m|^2,\qquad
    2-\tfrac32(m^{\mathsf T}Em)^2-2|\Pi_m E m|^2 .
$$
法向 $e_3$ 只读 $2 q_2$。$m$ 在第一、第二轴内时，令 $p=(m^{\mathsf T}Em)^2$，三项为 $3p/2,\,2(1-p),\,p/2$。第三条射线是 $p=49/625$，所以 $L_k$ 恰外推到 $p=0$。因此在 $O(r^{-6-\epsilon})$ 的误差内
$$
 \frac{U_k}{l_D^2}=\frac{3q_0+q_2}2,\qquad
 \frac{V_k}{l_D^2}=2q_2,\qquad
 \frac{L_k}{l_D^2}=2q_1,\qquad
 \frac{H_k}{6l_D^2}=q_0+q_1 .                                      \tag{4}
$$
对 (4) 作 $k$ 倍中心差分也有同类精度，对右边的算子是 $r\partial_r$。确实[旋转稿 (7)](rotate.md)在环带将缩放后的误差压至 $O(r^{-\epsilon})$，二阶导用[原格径向稿 (2) 后](sum.md)的一致上盖，内插得一阶导有严格余幂，最后中心差分代价 $O(r^{-1})$。此处不能直接把函数值的误差乘 $k$。

## 消去切向剪切

沿用 $Q_i=r^6 q_i$，令 $G=r^6 g$，$b$ 是原格共同转动后的迹核，$B=r^6 b$，圆点是 $d/d\log r$。对两个方向和置
$$
             A=Q_0+Q_1,\qquad D=Q_1+Q_2 .
$$
把[原格径向稿 (4) 前](sum.md)最后两个微分式相加，得
$$
          \dot A-\dot G=4A+2D-4G+O(r^{-\epsilon}).
$$
再用首式 $\dot G=3G+r^7 b'/6+O(r^{-\epsilon})$，得到
$$
 \boxed{\quad
     4A+2D-\dot A=4G-\dot G+O(r^{-\epsilon})
                   =G-r^7 b'(r)/6+O(r^{-\epsilon}).
       \quad}                                                       \tag{5}
$$
由 (4)，$r^6 Z_k/(6l_D^2)$ 正是 (5) 左侧加 $O(r^{-\epsilon})$。这里 $2D-2A=2(Q_2-Q_0)$，所以 (1) 的无导数部分没有 $W_k$。

按[原格径向稿 (3)](sum.md)和[原函数 (3)](primitive.md)，有
$$
       b(r)=f(r)+O(r^{-6-\epsilon}),\qquad
       b'(r)=f'(r)+O(r^{-7-\epsilon}) .
$$
第一式从整点用一阶界补齐。$b$ 的任意固定低阶缩放导数上盖取自同一环带插值，$|f^{(j)}(r)|\le C_j r^{-j} f(r/2)$ 用正谱。再以二阶上盖内插得第二式。由 $g'+3g/r=b'/6+O(r^{-7-\epsilon})$ 从无穷远回积，$g=O(r^{-6})$，遂得
$$
           g(r)=\tfrac16 f(r)+\tfrac12\int_1^\infty t^2 f(rt)\,dt
                                               +O(r^{-6-\epsilon}).
$$
代入 (5) 得 (2)。若 $r^6 f(r)\to0$，导数项由半尺度上盖同样趋零，尾项支配收敛。反向用 (3) 的下界与 $f$ 非增。于是得到 (3)。

## 单条极限上的严格性

沿 $X_{5k}\Rightarrow X$ 有
$$
 \boxed{\quad
    \frac{(5k)^6 Z_k}{l_D^2}\longrightarrow
       b_X(1)-b'_X(1)+3\int_1^\infty t^2 b_X(t)\,dt .
 \quad}                                                            \tag{6}
$$
非固定切线上右边严格正。只求 (6) 可直接用[分离极限及差分 (2)](force.md)和[轴向稿 (3)–(4)](axis.md)，不用原格余幂。沿实际列对每个固定正倍率 $s$ 测量 $Z_{[sk]}$，仍乘 $(5k)^6/l_D^2$，右边相应为
$$
              b_X(s)-s b_X'(s)+3\int_1^\infty t^2 b_X(st)\,dt .
$$
它除以 $s$ 后完全单调，因为 $b_X$ 为非负 Laplace 变换。原格也有同一性质到幂小误差，精确地说 (2) 右边除误差后的主项除以 $r$ 完全单调，未断言格点误差的任意阶差分有号。特别是三条射线的有限比较可以在每一条切线上直接感知非零迹，无须把单条切线的远端衰减充作全部切线的结论。
