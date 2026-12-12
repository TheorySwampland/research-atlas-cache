# 维数三偶标量与球面磁迹的乘积

本页研究有尺度律的实际切线。所引同题手稿是候选输入，未在这里独立审定。上游版本为 t13s `53550e6`、t13t `5f3ffff`、t13w `89369ac`。下面的读数需要同一标量的两次插入。它保留两磁系数为零的方向。

## 两条弦

设 $X$ 的单位轴距二点为一，维数为 $1/2<\Delta<3/4$。记 $p=3-2\Delta$。按[径向空间](../../20261211-conformal-locality/radial/space.md)，令 $\mathcal H=L^2(\mathcal G)$ 表示单位球面交资料的实二次空间。令 $M$ 为[能量三、翻号偶、全正交群不变的态](../../20261211-conformal-locality/choice/drift/spectrum.md)，$O_v$ 为 $v\in M$ 对应的初级插入。写

$$
 h_v=v,\qquad h_{v,z}=[O_v(z)]\in\mathcal H,\qquad |z|<1 .
$$

方括号表示先用点附近的有界代表，再条件到单位球面。$h_v$ 同时代表 $O_v(0)$ 和 $O_v(\infty)$，后者用反演坐标定标。二者的代表在球面相同。因三点式与二点规范，$E h_v h_{w,z}=\langle v,w\rangle$，$h_{v,0}=h_v$。给定 $|z|\le r_0<1$，这些代表都有一致上确界，常数乘 $\|v\|$ 或 $\|w\|$，见[两磁系数 (1)](../../20261211-conformal-locality/choice/drift/coefficient.md)。

对 $u,u'\in S^2$ 定义核

$$
 A_{v,w,z}(u,u')
   =\langle O_v(\infty)X(u)X(u')O_w(z)\rangle
                     -\langle v,w\rangle |u-u'|^{-2\Delta}.
$$

固定单位向量 $s$ 与两枚垂直于 $s$ 的单位向量 $a,b$，记
$u_\pm(a)=\sqrt{1-r^2/4}\,s\pm ra/2$，$A(a,r)=A_{v,w,z}(u_+(a),u_-(a))$。在前述条件下有

$$
 \boxed{
 \lim_{r\downarrow0}
    \frac{A(a,r)-A(b,r)}{r^p}
     =\frac{27\Delta}{64\pi^2 C_T}
       \frac{(a\cdot z)^2-(b\cdot z)^2}{|s-z|^5}
           \langle v,w\rangle .}                                    \tag{1}
$$

$C_T>0$ 用[应力二点 (2)](../../20261211-conformal-locality/radial/coefficient.md)的规范。对 $v=w$ 取单位向量，$s=e_3,a=e_1,b=e_2,z=e_1/2$，右边与 $v$ 无关且严格正。用两条弦相减可以同时消去热态、所有其它低标量和未知的三维标量三点型。

## 两磁检出失败时

记 $Y(f)$ 为 $X$ 在单位球面的线性磁迹，面积测度取 $d\Omega$。令 $\mathcal L\subset\mathcal H$ 为球内单磁窗径向向量所张的闭实子空间。它包含一切 $Y(f)$。若 $v\in M$ 的两磁系数 $c_X(v)$ 等于零，对每个 $|z|<1$ 和实光滑 $f$ 有

$$
         h_{v,z}Y(f)\ \perp\ \mathcal L .                             \tag{2}
$$

同时在 $L^2(S^2,d\Omega)$ 上有实自伴迹类算子 $A=A_{v,w,z}$，满足

$$
 \begin{split}
  \langle f,A g\rangle
    &=\langle h_vY(f),h_{w,z}Y(g)\rangle
           -\langle v,w\rangle\langle Y(f),Y(g)\rangle,\\
  \operatorname{Tr} A&=0 .                                         \tag{3}
 \end{split}
$$

对上述固定 $z=e_1/2$，$A_{v,v,z}$ 在任意非零 $v\in M$ 上均非零，有正、负两种特征值。甚至可以在每一条切线上固定两枚光滑实窗 $f_+,f_-$，使 $\langle f_\pm,A_{v,v,z} f_\pm\rangle$ 对全部单位 $v\in M$ 分别严格正、严格负并一致离零。若 $c_X(v)=0$，这给出完全发生在单磁空间正交补内的读数。两窗的构造见下文。

## 球面磁迹与核的识别

把球面光滑窗从内外任意薄带径向磨光。两点核是距离的 $-2\Delta$ 次幂。半径在 $[1/2,2]$ 内时，它由常数乘 $|u-u'|^{-2\Delta}$ 控制，后者在二维球面有有界行和。支配收敛给二次极限 $Y(f)$，Wick 矩上盖给任意固定有限阶矩收敛和 $\|Y(f)\|_k\le C_k\|f\|_{L^2(S^2)}$。$Y(f)$ 属于 $\mathcal G$，球内磨光再投影就得 $Y(f)\in\mathcal L$。

对球内一枚磁窗的径向向量，把它的代表反演到球外。与 $h_{v,z}Y(f)$ 的内积恰为一枚内 $O_v(z)$、一枚面磁窗、一枚外磁窗的分离配对。可先令内、外窗避开单位球面和反演极点。证明时球面两侧给定 $\mathcal G$ 条件独立，面磁迹本身已可测。内外分别用固定余量取代表，再在中间将面窗磨光，这给与普通分离矩相同的值。由[两磁三点式 (1)](../../20261211-conformal-locality/choice/drift/coefficient.md)得 (2)。

同理让球外代表换成 $O_v(\infty)$，球内放 $O_w(z)$，便得 (3) 的首式。若两枚面窗重叠，可先切成小片，舍去相邻两片的项。边长 $\delta$ 的片有 $O(\delta^{-2})$ 枚，每枚磁迹的二次范数 $O(\delta^{2-\Delta})$，舍去的总费用 $O(\delta^{2-2\Delta})$。两侧壳代表选在与面有固定正距处，均有界。因而没有额外的对角项。

## 小弦展开

以 $m=(u+u')/2$ 为中心，$r=|u-u'|$，$d=(u-u')/r$。令 $c_{q,j}$ 是两磁点在单位范数的能量 $q$ 偶标量 $E_{q,j}$ 上的投影系数，采用与 $c_X$ 同样的无穷远规范。令 $C_{q,j}(v,w)=\langle O_v(\infty)E_{q,j}(e_1)O_w(0)\rangle$。则

$$
 \begin{split}
 A_{v,w,z}(u,u')
   ={}&\sum_{2\Delta<q\le3,j}
       c_{q,j} C_{q,j}(v,w) |m-z|^{-q}r^{q-2\Delta}\\
     &+\frac{27\Delta}{64\pi^2 C_T}
       \langle v,w\rangle |m-z|^{-3}r^p
             \left((d\cdot\widehat{m-z})^2-\tfrac13\right)
          +O(r^{p+\eta}) .                                         \tag{4}
 \end{split}
$$

这里 $\eta>0$ 可依切线，$r$ 充分小，单位态和 $|z|\le r_0$ 下误差一致。使用以下输入。

* 以中点为心作[相撞投影](../../20261211-conformal-locality/choice/spectrum/slice.md#相撞时的低阶项)。两磁方向互换不改读数，奇数球谐消失。[偶通道严格界](../../20261211-conformal-locality/radial/space.md#传递与离散谱)使非真空翻号偶能量严格大于 $2\Delta$。能量不超过三的偶标量均为初级态。按 t13w [双镜最低层](../../20261211-scale-rigidity/mirror/level.md)，此处非标量只有自旋二的唯一应力。其余能量离三有严格间隙。每个标量三点式给 (4) 首行。
* 在 $T$ 态上，两磁投影系数为 $-3\Delta/(8\pi)$，见[磁四点投影](../../20261211-conformal-locality/radial/coefficient.md)。在 $O_v(\infty),O_w(z)$ 间的应力矩阵元系数为 $-9\langle v,w\rangle/(8\pi)$，由[时间截断稿的应力系数](../../20261211-conformal-locality/choice/spectrum/slice.md#自旋二的系数)作实极化。逆 Gram 因子为 $C_T^{-1}$，两个无迹张量收缩正好给 (4) 第二行。两条弦的中点相同，故相减即 (1)。

用于下文时还需要有限阶导数。局部坐标里对 $u,u'$ 各求任意固定阶微分，(4) 末项每次至多损失 $r^{-1}$。具体先使中点、方向和长度独立变化。以距离为单位，在半径二的球面上投影两枚分离磁点，其方向导数有统一二次界。固定一个物理半径的分隔球先由 $m$ 带着移动，外端平移导数用[局部平移 (1)](../../20261211-conformal-locality/local/translation.md)及外缓冲。长度通过中间的径向半群，$r\partial_r$ 每次只在能量 $q$ 上增加至多 $C(1+q)$，留固定正时间即可支付所有固定阶数，见[分开两端 (3)–(4)](../../20261211-scale-rigidity/mirror/independent.md)。再换回两点变量得所述界。近对的两枚其它标量与当前分隔球有固定余量，可用有界壳代表。$M$ 有限维，单位向量上一致。

## 迹类与检出窗

由 (4)，核在对角连续补零，且某个 $\delta>0$ 使任意固定阶 $k$ 的导数至多 $C_k r^{\delta-k}$。对角外核光滑。用光滑二幂分割在 $r\asymp\ell$ 的带上再按球面坐标分成边长 $O(\ell)$ 的小片对，每带只需 $O(\ell^{-2})$ 对，每个截断在换成单位片后有固定阶导数界。每个对应积分算子迹范数至多 $C\ell^{2+\delta}$。确实两片各在固定稍大方块内换元，按酉换元提取面积因子 $\ell^2$，其余光滑核在四维方块周期延拓的 Fourier 系数绝对和 $O(\ell^\delta)$，用六阶导数即可。每一 Fourier 项都是固定范数的秩一核。故整带迹范数 $O(\ell^\delta)$，二幂和收敛。每一带光滑且对角零，按同一 Fourier 展开迹零，给出 (3) 末式。

最后说明怎样取与单位态无关的两窗。直接从 (1) 只得到两弦有固定差值，各弦单独的符号可能依 $v$。固定上述 $s,a,b,z$，在球面上取共用起点 $s$ 的四条弦，终点为

$$
 y_\pm(a)=(1-r^2/2)s\pm r\sqrt{1-r^2/4}\,a
$$

以及 $b$ 对应的两点。记有号测度
$\nu=(\delta_{y_+(a)}+\delta_{y_-(a)}-\delta_{y_+(b)}-\delta_{y_-(b)})/2$。将 (4) 用于 $A_{v,v,z}$ 在 $\delta_s,\nu$ 两槽的配对。每个标量项的中点系数经正负平均后为 $|s-z|^{-q}+O(r^2)$，两组相减再乘 $r^{q-2\Delta}$ 得 $o(r^p)$，用到 $q>1$。应力项仍给 (1) 的严格正系数。固定充分小的 $r$ 后，$A(\delta_s,\nu)\ge c r^p$ 在单位态上一致。因 $A(s,s)=0$、$A(\nu,\nu)$ 有共同上盖，选固定充分小的 $\tau>0$ 得

$$
  \pm A(\delta_s\pm\tau\nu,\delta_s\pm\tau\nu)
                              \ge \tau c r^p .
$$

此处只将连续核对点质量积分，不把点质量磁迹当作随机变量。将这些点质量以充分小的球面光滑窗逼近，误差因 (4) 及有限维性在单位态上一致，得到所需 $f_+,f_-$。

## 缺口

若 $v$ 只由两磁点检出，$c_X$ 在 $M$ 上为单射，因而 $\dim M\le1$。本文没有得到该单射性。所得限制更具体。若 $\ker c_X$ 非零，则在磁迹乘法把该方向完全送入 $\mathcal L^\perp$ 的同时，(1) 的非零系数和 (3) 的有号起伏都必须由那里产生。若能独立排除这种情况，才可调用 t13t 的[一维消漂](../../20261211-conformal-locality/choice/drift/secant/phase.md)，且该稿仍要求全部实际切线各有尺度律。
