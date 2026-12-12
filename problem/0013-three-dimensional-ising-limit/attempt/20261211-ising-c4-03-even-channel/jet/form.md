# 物理能量正性给出的全次数降阶不等式

ising-max-03，Lacia。2026-12-12 UTC。采用[定向推进稿](row.md)、t16w [单轴存留 (2) 与其后的动量乘法][survive]（`404c3dde`）、t16y [有限传播 (1)–(5)][tube]（Git blob `ab9995ea6dbc`）、02 [能量二次项 (1)–(3)][speed]（`caad38865358`）和各自候选输入。沿用 t16y [最高行能量 (5)–(6)][ladder]（`59178244e06a`）的内带差商方法。这里用零质量 Taylor 系数，在逆二点权 $\tau$ 中计算，**不要求**该最高行稿的逐门槛有限时间轴宽。用 $P$ 表全光向共同上谱，$y=\log P,\ Z=\sqrt P$，$E$ 为物理时间能量。

## 零质量的第 $m$ 行

固定普通空间角 $m\in\mathbb Z$。取 $j\ge |m|$，
$$
      l_j=j+\delta,\qquad d=1/2+\delta,\quad
      u_j=(-1)^j(j+m)!(j-m)!\,a_{j,m},
                \qquad C_j(y)=e^{(l_j+1/2)y}u_j .
$$
$C_j$ 只在 $P$ 有上端时读作普通向量，$a_{j,m}$ 同 [共同角 (1)][degree]。定义角纤维上的矩阵
$$
 \begin{gathered}
   G_{kj}=\langle u_k,u_j\rangle,\qquad
   W_{kj}=4\langle u_k,V_0u_j\rangle,\qquad
   R_{kj}=(j^2-m^2)G_{k,j-1},\\
   L_{kj}=\frac{G_{kj}}{l_k+l_j},\qquad 0\preceq W\preceq G.
 \end{gathered}
$$
$V_0$ 是 $E$ 对 $Z$ 的二次项，随伸缩保持且与 $P$ 强对易。越界项按零。下文各矩阵只在任意有限表上取正性。$p$ 是实频率，和前稿的投影记号无关。有
$$
 \boxed{\quad
   W_{kj}\ \succeq\
        \left[
       \frac{R_{kj}/(l_j+ip)+\overline{R_{jk}}/(l_k-ip)}
                       {l_k+l_j}\right]_{kj}
                \quad(p\in\mathbb R).
      \quad}                                                       \tag{1}
$$
左边也指整个矩阵。特别用 $G$ 代 $W$ 后，在 Gram 为 $L$ 的形式基 $v_j$ 上，
$$
 \boxed{\qquad
     D_p v_j=l_j v_j-\frac{j^2-m^2}{l_j+ip}v_{j-1},\qquad
     \Re\langle v,D_pv\rangle_L\ge0 .
       \qquad}                                                      \tag{2}
$$
$L$ 是正定 Gram，因为它是 $s>0$ 上 $e^{-l_j s}u_j$ 的二次 Gram，各 $u_j$ 非零，有限组指数线性独立。它不同于 $C_j$ 在 $P\le1$ 的 Gram，后者分母多一。

## 内带能量

设 $f$ 为 $y$ 的光滑紧窗。则 $f C_j\in\operatorname{Dom}\sqrt E$，并在实窗时
$$
   \boxed{\quad
    \|\sqrt E\, f C_j\|^2
     =\int |f'(y)|^2 e^{2l_j y} W_{jj}\,dy
                -(j^2-m^2)\Re\langle f C_j,f C_{j-1}\rangle .
      \quad}                                                       \tag{3}
$$
对同一实窗和任意有限和 $C=\sum t_j C_j$，右边首项换成
$\int |f'|^2 e^{-y}\langle C,4V_0 C\rangle\,dy$，次项换成 $-\Re\langle f C,f\sum t_j(j^2-m^2) C_{j-1}\rangle$。

确实取 $E_h=2(1-\cos(h\sqrt E))/h^2$。在固定 $P$ 带内留出余量后，乘子在零质量锥上的首项为 $E$，更高各项有 $h^2$ 因子。对任意有限上端的 $w$，按存留稿 (2) 的乘法及 [标量稿][scalar] 的余弦 Taylor 论证，
$$
      \langle C_j,E_h w\rangle
           =-(j^2-m^2)\langle C_{j-1},w\rangle+O_{j,w}(h^2).
$$
这里只用从零到 $j$ 的有限 Taylor 系数。两端的 $C$ 一律截在比所需带大的固定上端，余弦的 $Z$ 传播宽度为 $|h|/2$。差商配 $f^2 C_j$，用
$$
  \langle f C,E_h f C\rangle
     =\Re\langle C,E_h f^2 C\rangle
                +\tfrac12\langle C,[f,[E_h,f]] C\rangle .
$$
双交换子由有限传播一致有界，弱极限为 $4e^{-y} f'(y)^2 V_0$，此处已计入 $1/2$。确实 $d y/d Z=2/Z$，对 $Z$ 的系数为 $V_0$，见 02 速度稿或先用传播差分在固定窄条分片。左侧 Fatou 后支配收敛给 (3)。复窗分实虚。尤其从 $f$ 的紧支一次 Sobolev 图到能量型域连续。

## 平移不变的二阶型

在实轴上取复光滑紧支标量函数 $f,g$。写
$$
   \mathcal Q_{kj}(f,g)
     =\langle\sqrt E\, e^{y/2} f(y)u_k,
                              \sqrt E\,e^{y/2}g(y)u_j\rangle .
$$
上段保证局部图连续性。由 $\mathscr U_t$ 使 $y$ 平移且能量缩为 $e^{-t}$，此型对两窗共同平移不变。支撑互离时为零，因 $E_h$ 在 $Z$ 上有限传播。故对有限行列有
$$
  \mathcal Q_{kj}(f,g)=
     \int\overline f(y)
        ( A_{kj}g(y)+C_{kj}^{(1)}g'(y)-W_{kj}g''(y))\,dy .
                                                                    \tag{4}
$$
说明阶数与系数。按两测试的分布核，平移不变给差变量上的分布，支撑在零，故为有限阶常系数微分式。两窗同乘 $e^{ipy}$ 时一次图连续给至多二次增长，故阶数至多二。最高项用 02 速度稿的相位二次式，在两窗支撑上取 $Z$ 的光滑函数等于 $2\log Z$；二次项恰为 $W$。自伴性给 $A=A^*,\ C^{(1)}=-(C^{(1)})^*$。正性即
$$
                 A+ip C^{(1)}+p^2 W\succeq0\qquad(p\in\mathbb R).
$$
可以测试足够长的平顶化平面波，并未要求每个径向点的被积式非负。

取 $g(y)=e^{l_j y}$ 于 $f$ 支撑的开邻域，移过差商并按上段对 $C_j$ 取降阶。余弦有限传播保证可把邻域外的 $g$ 换成相应的整份截断。次行的频率 $l_j-1=l_{j-1}$，故
$$
       A_{kj}+l_j C_{kj}^{(1)}-l_j^2 W_{kj}=-R_{kj}.
$$
互换两行共轭给同一多项式在 $-l_k$ 处取 $-\overline{R_{jk}}$。于是
$$
 A_{kj}+ip C^{(1)}_{kj}+p^2 W_{kj}
   =(l_k+ip)(l_j-ip) W_{kj}
          -\frac{(l_k+ip)R_{kj}+(l_j-ip)\overline{R_{jk}}}{l_k+l_j}.
$$
以可逆对角元作合同变换得 (1)，再以 $G$ 上盖 $W$ 得 (2)。

**范围。** 这份约束保留原来的次数单位，不能对每个 $u_j$ 任意独立重标后仍保留右边的降阶。它与只用 Lorentz 推进所得的[零角端点](../../20261211-conformal-locality/disk/endpoint.md)有不同输入。[双旋量检验](column.md)给出两者的区别。未得 $D_0$ 的正性。

[survive]: ../../20261211-conformal-locality/disk/survival.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
[degree]: ../../20261211-conformal-locality/disk/degree.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[speed]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[ladder]: ../../20261211-scale-rigidity/mirror/ladder.md
