# 正实源近极值的逐位置条件

本页推进[变分式 (2)–(4)](variation.md)。局部代换和正实部差商的思路来自本端 audit_radius 的交流。使用[双流根删除 (2)][del]、[实部符号][pick]、[斜率 (1)–(3)](../slope.md)及变分稿所引的候选输入。暂不对极值列另加分层代价，因那会改变局部代换所得的导数。

## 结论

沿用变分稿的 $X,Y,U,V,P_U,P_V,D,f,\epsilon,\delta$。对非负光滑紧支源 $h$，在允许位置上取下列导数的密度：
$$
   b_Z(h)=DQ_Z(h),\quad c_Z(h)=D(m_Z(h)[f]),\quad
   \ell_Z(h)=-D(b_Z(h)[f]),\quad
   H_X(h;\cdot)=\ell_X(h)+\epsilon(b_X(h)+c_X(h)).
$$
这里 $H_X(h;\cdot)$ 是密度，按 $h$ 积分后才是[变分稿](variation.md)的标量 $H_X(h)$。各密度非负。$0\le b_Z\le1$，$c_Z$ 由分离二点上盖。另有
$$
         0\le \ell_Z(h)\le 2m_Z(h)[f] b_Z(h)\le C b_Z(h) .        \tag{1}
$$
令 $c=P_V/P_U$，$ct^2<1$，$t>0$ 固定。对任一列光滑 $g_n\ge0$ 满足 $J_t(g_n)\to M_t$，以下取 $d\mu_n=g_n\,dx$，$H_n=H_X(g_n/t;\cdot)$，$L_n=\ell_Y(g_n)$。则
$$
 \boxed{\quad
     \|L_n-H_n/t-\delta\|_{L^1(\mu_n)}\to0,
      \qquad \|(H_n/t-ct^2 L_n)_+\|_{L^1(\mu_n)}\to0 .\quad}      \tag{2}
$$
特别地，在去掉 $\mu_n$ 质量趋零的一组点后，统一有
$$
 \begin{aligned}
       \delta-o(1)\le L_n&\le\delta/(1-ct^2)+o(1),\\
        H_n&\le ct^3\delta/(1-ct^2)+o(1),\\
        b_Y(g_n)&\ge \delta/C-o(1),\qquad
        b_X(g_n/t)\le ct^3\delta/(\epsilon(1-ct^2))+o(1).
 \end{aligned}                                                      \tag{3}
$$
没有断言近极值列在普通体积下的支撑具有正测度下盖。

### 一阶密度

在有限图令 $z$ 为远站。对[双流根删除 (2)][del]的 $\Gamma_{iz}$ 沿任一非负探针 $f$ 微分，删图与未删图在原场下的探针磁化之差介于零与原磁化之间，由 GKS。这给 $0\le-\partial_f\Gamma_{iz}\le2 m[f]\Gamma_{iz}$。同除对应远端二点，取自由耗尽、远端及格宽极限，又用实际磁荷导数的对称性，得 (1)。分离探针的磁化统一有界，由空盒上的全正臂。所有上盖先作非负测试再作密度。对 $\ell$ 还可从[斜率稿](../slope.md)得到 $\ell^2\le4 K_Z(f,\cdot)b_Z(1-b_Z[f])$。这里只使用 (1)。

## 非负子源方向的一致导数

取 $0\le v\le h$，先限光滑。实区间 $|s|\le1/4$ 上，$Q_Z(h+s v)$、$m_Z(h+s v)[f]$、$b_Z(h+s v)[f]$ 的任意固定阶导数有不依 $h,v$ 的上盖。

前两项是 $\Re s>-1$ 上实部非负的全纯函数，在实轴的紧子区间上值一致有界。磁荷可另加 $a f$，$0\le a\le1$，仍然成立。实部符号见[正实部证明][pick]，其单站 Lee–Yang 分式只需各场坐标实部非负且在所用半平面内可由严格正者逼近。原格及切线极限的分母在实参数时严格正，故应用 Hurwitz。对实 $s$，磁荷上盖用公共支撑，磁化上盖用与 $h$ 的分离。半平面到圆盘的分式变换或 Harnack 配合 Cauchy 就给前两项及带 $a f$ 磁荷的导数上盖。

最后一项用
$$
      F_a(s)=\frac{Q_Z(h+s v+a f)-Q_Z(h+s v)}a,
                \qquad a=2^{-l}.
$$
沿 $f$ 的二阶上盖给 $F_a$ 对目标的实轴误差 $O(a)$，一致于 $|s|\le1/2$。因此 $F_a-F_{a/2}$ 的实轴上界为 $O(a)$，其 $N$ 阶导数上界为 $O_N(a^{-1})$。用固定 $N$ 点、步长 $a^{2/N}$ 的差分逼近 $j$ 阶导数，$0<j<N/2$，两份误差分别为 $O_N(a^{1-2j/N})$ 和 $O_N(a^{-1}a^{2(N-j)/N})$。当 $l$ 充分大，差分点留在扩大区间内，初始有限项直接估计。对 $l$ 求和证明最后一项的结论。

## 逐位置试验

任一光滑 $0\le v_n\le g_n$，试验 $g_n+s v_n$。由上节的一致二阶估计、双向参数可行及近极值性，
$$
          \int(L_n-H_n/t-\delta) v_n\,dx\to0                        \tag{4}
$$
一致于 $v_n$，因任意选择都成立。

另只将 $v_n$ 作[微观替换 (2)](variation.md)，保留 $g_n-v_n$。对每个固定 $n,v_n$ 与充分小的 $s>0$，得到
$$
 \begin{aligned}
        M_t\ge{}&B_X((g_n-v_n+c_U(s)v_n)/t)\\
                &-D_Y(g_n-v_n+c_V(ts)v_n)-\delta |g_n| .
 \end{aligned}                                                       \tag{5}
$$
确实在替换的每枚入选胞中，先从保留背景挖去距中心不超过胞宽 $\tau$ 倍的部分。对固定 $n$，其总质量损失 $O_n(\tau^3)$，对磁荷、分离磁化及梯度的影响由 (1) 和 $c,b$ 上盖控制，独立于脉冲的峰值。先取脉冲的短距极限，代换软源可放在更小的 $\tau^2$ 倍胞宽内。再补回挖空部分，最后送 $\tau$ 至零。式 (5) 已无误差，对 $n$ 无需同一微观尺度。

用 $c_U(s)=1-P_U s^2+O(s^4)$ 等式和上一节的统一导数，
$$
      M_t-J_t(g_n)\ge s^2 P_U\int (H_n/t-ct^2 L_n)v_n\,dx
                                         -C_t s^4 .
$$
先对 $n$ 取上极限，再令 $s\downarrow0$。在 (4) 及此处，可令 $v_n=g_n\chi_n$，用 $0\le\chi_n\le1$ 的光滑逼近测试任一可测集合，各自的有限测度近似即可。取相应函数正负部分的支集便得 (2)，再由 (1) 得 (3)。

## 近极值的统一三次能量

写 $\mathcal E_Y$ 为[连续容量稿][cap]的三点直径能量。按 (3) 可取 $0\le w_n\le g_n$，$|g_n-w_n|\to0$，使任意非负 $v\le w_n$ 均有 $Q_Y(v)\ge\zeta |v|$，其中 $\zeta>0$ 固定，取小于 $\delta/C$。事实上对 $g_n$ 的活跃好集限制得到 $w_n$，再用 GHS 沿线积分即可。允许有界可测窗，用共同支撑的有界密度逼近平移上述结论。

于是
$$
        \mathcal E_Y(w_n)\le C\zeta^{-3}|w_n| .
$$
一份证明是按[分盒损失到能量](../audit/compact.md#从分盒损失到三次能量)的 (4)，先在整盒层应用该文的单列估计。另可对任意子源先用[容量式][cap]取得一个能量可控且质量至少 $c\zeta$ 比例的子测度。对余量反复抽取，用[三次能量的等价网格范数][norm]及三角不等式对立方根求和，也得一致上界，常数可有较差的 $\zeta$ 依赖。这里**不**由有界性推出这列的能量尾一致趋零。若另加[分层选权](../audit/compact.md)，则 (4) 的条件须重新计入新增的一阶导数。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[cap]: ../../20261211-scale-rigidity/capacity/continuum.md
[norm]: ../../20261211-scale-rigidity/capacity/dual.md
