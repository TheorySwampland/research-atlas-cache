# 平方根尺度的转动相位

ising-c4-02，Lacia。候选推导，依赖 [逐枚角尾](../tail.md)、[质量联合](joint.md) 和 [全轨道自旋](../balance/spin.md) 的上游输入。下列移频式适用任一实际切线，也适用该稿的 $\sigma$ 有限伸缩不变测度。与 [06 的移频 (2)](../../20261211-c4-06-exterior-response/scalar/spin.md) 的紧剖面及 $o(\sqrt v)$ 位移不同，这里使用纯 $Y_v^\natural$，在离零的角窗投影内以较小代价搬运输入，并保留下一阶相位。

## 结论

沿用 [联合稿的定义](joint.md#纯角尾)，$E_v(u)=\|u\|^2+\|Mu/v\|^2$，令 $D_v=(1+M^2/v^2)^{1/2}$。取 $f\in C_c^\infty(\mathbb R^\times)$，定义
$$
    K_v(f)=G(e^{ivx}f)Z,\qquad
    s_v(h,w)=\int_0^h\frac{dt}{1+2wt/v+wt^2/v^2}.
$$
以下 $v\to+\infty$。对所有 $|h|\le v/4$，
$$
 \boxed{\quad
 \left\|D_v\big(K_{v+h}(f)-
       \exp(-i L_v s_v(h,r_v))K_v(f)\big)\right\|
     \le C_f\left(v^{-1/2}+\frac{|h|\log(2+v)}v\right).
 \quad}                                                            \tag{1}
$$
特别地，对有界实 $u$，取 $h=u\sqrt v$，
$$
 \boxed{\quad
  \left\|D_v\big(e^{ihL_v}K_{v+h}(f)
                  -e^{iu^2 r_v L_v}K_v(f)\big)\right\|
      \le C_{f,u}\,\frac{\log(2+v)}{\sqrt v} .
 \quad}                                                            \tag{2}
$$
$L_v=-2MS/(v^2+M^2)$ 与 $r_v=v^2/(v^2+M^2)$ 强对易。符号选取与 $K_v(f)$ 的相位 $e^{ivx}$ 有关。

在全轨道不变测度上，对任意 $g\in C_c^\infty(\mathbb R^\times)$，(2) 给出
$$
 \lim_{v\to\infty}
     \langle D_v K_v(g),D_v e^{iu\sqrt v L_v}K_{v+u\sqrt v}(f)\rangle
       =\frac B\pi\int \overline{g(x)} f(x)\,
               \left(\int e^{-iu^2 w x}\,d\beta(w)\right)
                                      \frac{dx}{x^2}.                \tag{3}
$$
在单枚切线上，右端改为 $\langle g(X)\iota Z,e^{-iu^2 W X}f(X)\iota Z\rangle$。$W=\rho(\{X\})$ 逐共同谱点读取。故平方根移频对连续部分的这个二次相位无响应。若在某个离零开区间对其全部紧测试及所有 $u$ 都可在 (2) 中省去第二项的相位而仍有强趋零，则在全轨道情形 $B\beta((0,1])=0$。事实上令 $g=f$ 取实部并与 (3) 相减，非负的 $1-\cos(u^2wx)$ 在小非零 $u$ 时检测每个 $w>0$。

## 一枚切线上的全纯界

记 $Y_p^\natural=\mathscr R(p)N_p$。一枚固定切线的向量
$$
       \mathcal Y(p)=\frac{p^2}{2}h Z_p+
                  \frac{p^2}{p^2+M^2}(v_p-2p v_p')
$$
在正实 $p$ 上正是 $Y_p^\natural$。取 $p$ 在含 $[1/2,3/2]$ 的固定小复邻域 $U$，其闭包在 $\Re p>0,\ \Re p^2>0$ 内。该函数在 $D_1$ 图范数中全纯，且有与切线无关的上界。

确实 [单切线长度核 (3)](../balance/zero.md#单纤维尾界的核验) 取 $a=p$ 即可延到 $U$，在每个 $\Lambda>R$ 带上用原恒等式的全纯唯一性。核上盖改成 $C e^{-cR}\min(1,(MR)^{-1})$。故 $h Z_p,\sqrt h Z_p$ 都是局部一致有界的全纯向量，对 $h Z_p$ 还需核实 $M$ 图界。用 [单纤维调和估计](../balance/energy.md#单纤维调和估计) 及其紧质量近似，对实截断 $g_j(x)=x^2/(1+x^2/j^2)$ 有
$$
     \|M G(g_j) Z_p\|^2+(\Re p^2)\|G(g_j)Z_p\|^2
               \le 4\|\sqrt h Z_p\|^2 .
$$
原证明用的是 $\Re\langle(M^2+p^2)Z_{p,\epsilon},G(g_j)^2 Z_{p,\epsilon}\rangle$。因 $M^2+p^2$ 乘近似后仍只含两个长度支在 $[0,C\epsilon]$ 的点源项，且 $p$ 只作有界系数，此实部仍趋零。$Z_p$ 不必是实向量。$G(g_j)\to h$ 后用闭型下半连续。由闭算子 $M$ 的有界谱截断测试以及图范数局部有界即得图全纯性。校正波的有理项用 [质量上盖](../balance/ward.md#有界质量嵌入) 直接积分。故对 $p\in U$ 和实 $v\ge2$，由单位换元到另一枚实际切线，
$$
                \|D_v\mathcal Y(vp)\|\le C \sqrt v .                \tag{4}
$$

在 $\sigma$ 有限不变测度上需要先证明整份 $\mathcal Y(p)$ 的全纯图界。在实区间上逐切线用 [全轨道自旋 (3)](../balance/spin.md#具有可积包络的增量) 的上盖 $G_I\in L^1\cap L^\infty$。在上下半圆盘中，对图向量的标量测试用两常数定理，直径为实段，弧上用上面的统一界。直径中段附近的弧调和测度小于 $1/2$，故在缩小的固定复邻域有 $C G_I^{1/2}$ 上盖。可用有限多枚有余量的圆盘覆盖，实轴上先把 $I$ 略扩大。若 $G_I=0$，全纯唯一性给全零。由平方可积上盖及 Cauchy 积分得到直积分中的图全纯性。单位换元仍给 (4)。这一步不能把两份可能分别不可积的应力项拆开求平方平均。

## 固定角窗里的导数

令 $P_v$ 为 $L_v$ 的任一离零有界闭集投影，可同时取正负两段。对实 $p\in[1/2,3/2]$，有
$$
                    \|D_v P_v\mathcal Y(vp)\|\le C_P.
$$
这是因为 $D_v$ 与 $D_{vp}$ 的比有界，且 $L_v/L_{vp}$ 是离零有界倍率，故用 $L_{vp}$ 的稍大离零光滑窗即可。在单纤维上用 [有号角尾 (1)](../tail.md) 的一致上界，在全轨道上用 [联合稿 (5)](joint.md#在慢变输入上平移总动量)。

仍用两常数定理，在 $p\in[3/4,5/4]$ 的上下小半圆盘上，弧调和测度在离两端固定距离处至多为 $C|\Im p|$。可将半径 $a$、中心 $p_0$ 的上半圆盘用 $(z-p_0+a)/(p_0+a-z)$ 送入第一象限，调和测度为该数辐角乘 $2/\pi$。用 (4) 得内部上盖 $C_P\exp(C|\Im p|\log(2+v))$。在半径 $c/\log(2+v)$ 的圆周作 Cauchy 估计，得
$$
 \left\|\frac{d}{dp}\big(D_v P_v\mathcal Y(vp)\big)\right\|
                \le C_P\log(2+v),\qquad 3/4\le p\le5/4 .
                                                                    \tag{5}
$$
相同证明在固定任意阶给相应对数幂。特别这一步的 $P_v$ 不随求导参数改变。

## 图移频

在单枚切线上，由 [有号角尾 (3) 后](../tail.md) 的向量误差，有
$$
    K_v(f)=-\mathscr R(v) f(L_v) Y_v^\natural
                                      +O_{E_v^{1/2}}(v^{-1/2}).      \tag{6}
$$
在全轨道测度上也有此误差阶。重复 [联合稿 (4)](joint.md#在慢变输入上平移总动量) 时，(4) 在复圆盘的普通 Cauchy 估计给 $\|D_v(Y_{v+s}^\natural-Y_v^\natural)\|\le C|s|/\sqrt v$，所以该稿中积分的代价为 $O_f(v^{-1/2})$。换轴相位逼近仍用 [总动量平移 (3)](../spin.md#把自旋谱乘法化成换轴)。

同样在 $v+h$ 用 (6)。对 $|h|\le v/4$，两图范数一致等价，且 $f(L_{v+h})-f(L_v)$ 的范数为 $O_f(|h|/v)$，支在固定的稍大 $L_v$ 窗。由 (5) 和实轴固定窗上盖，先换输入再换窗，得
$$
  K_{v+h}(f)=\mathscr R(v+h)\mathscr R(v)K_v(f)+
     O_{E_v^{1/2}}\!\left(v^{-1/2}+\frac{|h|\log(2+v)}v\right).
$$
每个自旋上的有理相位积分正是 (1) 的指数。对 $h=u\sqrt v$，$s_v(h,r_v)=h-u^2 r_v+O_u(v^{-1/2})$。在 $K_v(f)$ 上用此相位展开时，先以 (6) 将 $L_v$ 限在 $-\operatorname{supp}f$，避免在无界谱上展开。故有 (2)。

最后 $\mathscr R(v)$ 将 $L_v$ 换号并保持 $r_v,D_v$。以 (6) 换回 $Y_v^\natural$，按 [质量联合 (6)](joint.md) 的极化即得 (3)。本页没有得到可省去该相位的物理条件。
