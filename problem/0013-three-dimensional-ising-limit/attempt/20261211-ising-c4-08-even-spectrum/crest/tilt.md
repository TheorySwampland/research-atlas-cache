# 法向带上的两份局域代表与纵向移窗

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。采用 [08 热核宽度的法向壳 (1)–(9)](../pencil/window.md)、[03 纵向窗 (2)–(4)](../../20261211-ising-c4-03-even-channel/seam/mellin.md)、[03 薄剖面 (3)–(4)](../../20261211-ising-c4-03-even-channel/seam/barrier.md)、[08 点型 (3)–(4)](../operator.md#正间隙上的型) 及全部上游。以下沿用法向壳稿的实际磁切线有限轨道窗和两侧有界代表 $x=A\Omega=A'\Omega$。$A$ 在右楔 $u<0<v$，$A'$ 在对楔，$R_x=A'-A$，两者有有界 $a$ 交换子，$ax$ 存在。常数可依赖此固定输入。所有密度均只读 $x$。

## 可代回的估计

任取
$$
          1<r<2<d,\qquad \gamma=3(r+d)/2 .
$$
沿用法向壳稿 (3) 的 $\delta=P^{-3}$、$l=L/P$、$\sigma=\sqrt{\delta L}$ 及
$E=\mathbf1_{\{1\le\delta a\le2\}}$。改用下文的右楔窗 $\eta_R,\phi_R$ 定义 $J_L(g)$，则该稿 (3) 不变。取单位坐标
$$
      (u',v',Y)=(u/\delta,v/L,(y-c)/\sigma),
$$
记 $U_c$ 为回原单位的酉。在单位坐标内取
$$
     w_R=T_{YY}(\eta_R\phi_R H)\Omega,\qquad
                \operatorname{supp}H\subset[-2,2],\quad\|H\|_1\le1 .
$$
亦允许把 $w_R$ 换成 $Nw_R$，此时另要求 $\|H'\|_1\le1$。$N$ 是该单位的反向零旋转。对每个固定 $D\ge1$、整数 $m\ge1$，令 $Q=C_D m^r$，有
$$
 \boxed{\quad
     \|E R_x U_c w_R\|
        \le C_{x,D}\left[e^{-Dm}
             +m^\gamma\left(Q\delta+
              \sqrt{d_x(c;CQL,CQ\sigma)}\right)\right],
 \qquad
 d_x(c;t,h)=\mathbb E_x\min(1,t\Lambda([c-h,c+h])) .
       \quad}                                                       \tag{1}
$$
和原稿 (5) 的区别是保留左端的 $E$。代入该稿 (6) 时，第二行保留 $\|E R_xU_{c_i}Nv_i\|$ 即足够，因为 $N,a,E$ 强对易。故 (2) 的结论可取
$$
          \theta=\gamma+r(1-\alpha),\qquad 1/3<\alpha<2/3 .         \tag{2}
$$
给定 $\alpha$，可取任意严格大于 $9/2+1-\alpha$ 的指数。证明既不引入 $A^*\Omega$ 的密度，也不要求 $a$ 与变形后的代表有一致有界交换子。

## 纵向分支点的平滑平均

取法向实 Gevrey $r$ 阶窗 $\eta_R$ 紧支在 $(-1,0)$，$\eta_L(u)=\eta_R(-u)$。取支撑充分窄的非负非零窗，使两份 Fourier 变换在 $[1/2,3]$ 无零点。以下 Fourier 用正相位。另取 $\xi$ 为支在 $(1,2)$ 的 Gevrey $r$ 阶非负非零窗。在上、下半平面各取
$$
      \widehat\phi(z)=i c_d\int_1^2
                    \xi(t)\exp(-(z+t)^{1/d})\,dt,\qquad
                      \int_0^\infty\widehat\phi(b)\,db=i .          \tag{3}
$$
采用主支，$c_d>0$ 由后一式确定。上半平面边值的逆窗为 $\phi_R$，下半平面的为 $\phi_L$。在正轴两者有相同 Fourier 读数。注意 $\widehat\phi(0)$ 可以不为零，纵向重构只用
$$
                  \int_0^\infty L\widehat\phi(bL)\,dL/L=i/b
                                  \qquad (b>0).
$$
按 [03 纵向窗 (2)](../../20261211-ising-c4-03-even-channel/seam/mellin.md#截掉原点和无穷远的费用)，所需的普通 $Cl^{-1/4}$、负阶 $CP^{1/4}L$ 两项上盖只用纵窗 Fourier 变换的有界性和无穷端衰减。故 [08 热核宽度的法向壳 (3)](../pencil/window.md#改在正频率分割) 的换窗成立，其中把法向 $G$ 换成 $\widehat\eta_R$，在支于 $(1/2,3)$ 的紧带中作比即可。没有纵向零频的真空附加项。

说明 (3) 的时空上盖。单独的 $g(z)=\exp(-z^{1/d})$ 在任一闭半平面有 $C\exp(-c|z|^{1/d})$ 上盖。故其逆 Fourier 核 $g^\vee$ 分别支在正、负半轴，原点平坦，各阶导数的上确界至多 $C^{k+1}k!^d$。支撑由闭半圆积分，导数直接按频率绝对矩估计。移窗后逆核为
$$
                   i c_d\,g^\vee(v)\int_1^2\xi(t)e^{ivt}dt .
$$
末因子的 $k$ 阶导数至多 $C^{k+1}e^{-c|v|^{1/r}}$。确实对 $t^k\xi(t)$ 分部 $j$ 次时，$t^k$ 的 $i$ 次导数在固定复圆盘由 $C^{k+i+1}i!$ 控制，合计 $C^{k+j+1}j!^r$，再优化 $j$。于是两份逆窗同有
$$
       |\phi^{(k)}(v)|\le C^{k+1}k!^d e^{-c|v|^{1/r}} .             \tag{4}
$$
乘任意固定次坐标幂或求固定次附加导数亦然。纵向紧截断到 $|v|\le2Q$，在 $|v|\le Q$ 不动，用 Gevrey $r$ 阶窗，仍有 (4) 的统一上盖。尾的固定能量图误差为 $O_{D_1}(e^{-D_1m})$，只需在 $Q=C_Dm^r$ 中先选足够大的常数，$D_1>D$ 固定。

## 两种能量分开计费

单位坐标内仍把两光向生成元写成 $a,b$。令 $P_{i,j}$ 为 $a,b$ 的联合单位带 $[i,i+1)\times[j,j+1)$ 投影。设
$$
       I=1+i+k,\qquad J=1+j+l.
$$
由 [08 点型 (3)](../operator.md#正间隙上的型) 在两槽能量均小于 $H_0$ 时取间隙 $H_0^{-1}$，得到点型范数 $C H_0^3$，任意子带均可。取推进后的坐标 $u''=u'/h,\ v''=hv'$，则 $a''=ha,\ b''=b/h$。选 $h=\sqrt{J/I}$，两槽通常能量不超过 $C\sqrt{IJ}$。由张量协变，
$$
 \begin{split}
    \|P_{i,j}T_{YY}(\mathrm{point})P_{k,l}\|&\le C(IJ)^{3/2},\\
    \|P_{i,j}T_{u'Y}(\mathrm{point})P_{k,l}\|&\le C I^2J .
 \end{split}                                                       \tag{5}
$$
第二行多出 $1/h$。反向零旋转的场为 $Y\partial_{u'}+v'\partial_Y$，故 $Nw_R$ 除了微分窗，只多出 $T_{u'Y}$ 指标。坐标幂、$\partial_{u'}\eta_R$ 与 $H'$ 均符合前述窗的统一估计。左楔同理。

令 $B_0$ 为这样的任一涂抹，可已截在 $2Q$ 内。对 $u',v'$ 分别提出联合带间相位，余下生成元每阶只花固定的指数因子。用法向 Gevrey $r$ 阶及 (4) 分别分部优化，得到
$$
    \|P_{i,j}B_0P_{k,l}\|\le
        C\big((IJ)^{3/2}+I^2J\big)
                \exp(-c|i-k|^{1/r}-c|j-l|^{1/d}).
$$
对形式伴随相同。长度 $2n$ 的真空乘积路径中，分别记两种带增量绝对值和为 $X_1,X_2$。沿途可令 $I\le C(1+X_1), J\le C(1+X_2)$。半份指数至少给出 $\exp(-c'(X_1^{1/r}+X_2^{1/d}))$。用来支付全部多项式时，每槽至多付
$$
           C\max(n^{3(r+d)/2}, n^{2r+d})=C n^\gamma ,
$$
后一等式用 $r<d$。具体将多项式的两项按较大者作 $2n$ 次幂，各自对 $X_1,X_2$ 优化。剩下半份指数逐个增量求和。由此与 [03 显式高矩 (11)–(14)](../../20261211-ising-c4-03-even-channel/segment/gevrey.md#高矩中共享能带损失) 同样，对正偶整数 $n$ 有
$$
                       \big\||B_0|^n\Omega\big\|
                                \le (C n^\gamma)^n .                \tag{6}
$$
这里是单格估计，只用两方向的联合能量带，不涉及横向格数。

右楔将纵窗截到 $2Q$，左楔不必截。用共同平移光滑域、从属性和右谱截断，如 [03 两侧逼近的分片论证](../../20261211-ising-c4-03-even-channel/seam/pair.md#不微分横向振幅的图界)。在 $C_{D_1}m^\gamma$ 截断，(6) 取 $m\le n<m+2$ 的偶数。将所得有界算子搬回原单位，记为 $B_R,B_L$。写 $w_L$ 为对应左窗的单位向量，此处指按新单位读出的向量、不要求范数为一。则
$$
      \|B_R\|+\|B_L\|\le C_{D_1}m^\gamma,\qquad
          \|B_i\Omega-U_cw_i\|\le C_{D_1} e^{-D_1m}
                                  \qquad(i=R,L).                   \tag{7}
$$
两份近似的是不同向量。右楔紧盒可取 $-u'\le1,\ v'\le2Q,\ |Y|\le2$。边界处用平坦性和内截断在核上逼近，闭图传递对易即可。

## 只在投影带上匹配

取 $\chi$ 为紧支在 $(1/2,3)$、在 $[1,2]$ 为一的 Gevrey $r$ 阶窗，置
$$
               m_R(t)=\chi(t),\qquad
               m_L(t)=\chi(t)\widehat\eta_R(t)/\widehat\eta_L(t),
           \qquad M_i=m_i(\delta a).
$$
两份乘子均紧支 Gevrey $r$ 阶，因分母在固定紧段离零。若
$m_i(t)=\int\mu_i(s)e^{ist}\,ds$，则 $|\mu_i(s)|\le C e^{-c|s|^{1/r}}$。按正频率的真空波，
$$
                    M_R U_cw_R=M_L U_cw_L .                         \tag{8}
$$
对 $Nw_i$ 仍成立，因为反向零旋转与法向动量强对易。在原单位用的是 $N-c a$ 的相应倍数，仍与 $a$ 强对易。无须微分乘子比值。

以 (8) 和 $[a,A]$ 的有界性得
$$
        E R_x U_cw_R
              = E\big(M_R A'U_cw_R-M_L A U_cw_L\big)+O_x(\delta).
                                                                    \tag{9}
$$
具体由 $EM_R=E$，只对 $A$ 项先将 $M_R$ 移到右边，换成 $M_L$ 后再移到左边。两次支付 $\delta\|[a,A]\|\int|s\mu_i(s)|ds$。新单位单格向量范数有统一上盖。

## 预留法向平移的空间

用 [03 薄剖面 (3)](../../20261211-ising-c4-03-even-channel/seam/barrier.md#把一枚紧集放在变形楔的类空补) 在新单位作法向位移 $-8Q$，平台高 $C Q$，半宽 $C Q$，再搬回原单位。记对应的单位酉为 $V$，$\widetilde A=VAV^*$。则
$$
             \Delta=\|Vx-x\|
                 \le 8Q\delta\|ax\|
                          +2\sqrt{d_x(c;CQL,CQ\sigma)} .            \tag{10}
$$
对于 $|s|\le Q$，写 $U_s=e^{is\delta a}, B_{i,s}=U_s B_i U_s^*$。两份 $B_{i,s}$ 都与 $\widetilde A$ 对易。右份的整个平移盒有 $-1-Q\le u'\le Q,\ v'\le2Q,\ |Y|\le2$，故前述平台可按薄剖面 (3) 同时选取。左份只须用 $u'<Q,\ v'<0$。特别 $s=0$ 时两者均与 $\widetilde A$ 对易。$B_R$ 与 $A'$ 对易，$B_L$ 与 $A$ 对易。

在 (9) 先用 (7) 把 $U_c w_i$ 换成 $B_i\Omega$，再将 $A',A$ 都换成 $\widetilde A$，后一步至多花 $C_{D_1}m^\gamma\Delta$。为把 $M_i$ 移过 $\widetilde A$，在 $|s|\le Q$ 使用
$$
          [U_s,\widetilde A] B_i\Omega
                   = B_{i,s}(U_s-1)Vx .
$$
确实第一项由 $B_i$ 与 $\widetilde A$ 对易，第二项由 $B_{i,s}$ 与 $\widetilde A$ 对易。右侧范数不超过
$$
            C_{D_1} m^\gamma
                   \big(2\Delta+\delta|s|\|ax\|\big).
$$
在 $|s|>Q$ 直接用 $2\|A\|\|B_i\|$ 及 $\mu_i$ 的指数尾。先取 $D_1>D+2$，在 $Q$ 中相应增大 $C_D$。积分后两份交换误差合计至多 $C_{x,D}(m^\gamma(\Delta+\delta)+e^{-Dm})$。剩余
$$
                  E\widetilde A(M_R B_R\Omega-M_LB_L\Omega)
$$
由 (7)–(8) 为 $O_{x,D}(e^{-Dm})$，证明 (1)。

## 回到热核宽度

在 [08 热核宽度稿 (6)](../pencil/window.md#固定宽度窗内合格) 中保留两处 $E$，其余合格和区间积分不变。中段 $m=n$，由 $L\sigma=l^{3/2}$，(1) 在平方后积分再开方产生
$$
         n^\gamma (Q^2 L\sigma)^{(1-\alpha)/2}
                       \le C n^{\gamma+r(1-\alpha)}l^{3(1-\alpha)/4}.
$$
小 $l$ 取 $m=\lceil|\log l|\rceil$，旧稿中 $4d+1$ 次的对数只需 $\gamma+r$ 次，仍可积。远处横窗仍用平坦的 Schwartz 核和法向紧窗作分离。因而 $1/3<\alpha<2/3$ 对纵向两端的可积性没有改变，得 (2)。所有操作逐标签适用，平台与截断参数有统一上盖。

**范围。** 本稿仅在给定法向谱带上比较两份真空波。对纵向乘子没有使用同样的交换，因为原单位的纵向平移是 $L$ 的倍数，(10) 不能控制全空间这种平移。
