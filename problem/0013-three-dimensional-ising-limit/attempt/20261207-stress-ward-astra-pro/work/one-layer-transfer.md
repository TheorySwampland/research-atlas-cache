# 一个法向格步上的精确换序与中间真空

切面坐标和 $T=e^{-H}$ 沿用[原转移与外磁态](cut-transfer-cone.md)。以下 $M_x=Z_x$ 乘以层自旋，$y=x+q$，$q=e_1$，$\gamma=\sinh(2\beta_c)/4$。用 $D K D$ 的同一对相邻格层，保留两份实际磁态 $\Phi_f,\Phi_g$。定义
$$
 K_s(x)=M_x T^s M_y-M_y T^s M_x ,\qquad s=1,-1.
$$
则逐面元正向插入满足
$$
       K_1(x)=-T K_{-1}(x)T.                                         \tag{1}
$$
在有限横截面上直接用 $T=DKD$ 核验。$D$ 对角，$K$ 是单点矩阵的张量积，故 $T M_x T^{-1}=D(KM_xK^{-1})D^{-1}$ 只可翻转 $x$ 自旋，与 $M_y$ 对易，因为 $y\ne x$。这样 $T M_x T^{-1}M_yT=M_y T M_x$；交换两点、相减，即得 (1)。该等式在物理无限自由态按矩阵元理解。$(T^{-1}M_xT)$ 的局部共轭范数有限，外磁窗有正法向缓冲；故每项可在有限切盘先作横截面耗尽，再求整面。无需给任意无限体积向量定义 $T^{-1}$。

## 原剪切中可计算的投影

把 $K_1$ 写成 $(K_1-TK_{-1}T)/2$。在这**同一精确恒等式**的两个中间传播位置同时插入层真空投影 $P_\Omega=|\Omega\rangle\langle\Omega|$，其余用 $1-P_\Omega$。这是对两个方向对称的分拆。有向真空核为 $B_x=M_xP_\Omega M_y-M_yP_\Omega M_x$。完整单位剪切的真空分量在每枚面元为 $(B_x-TB_xT)/2$，非真空分量是上述两个方向同时取互补投影的读数。因此在原归一化
$$
 \begin{split}
 N_1&=N_{\Omega}^{\rm sym}+N_{\perp}^{\rm sym},\\
 N_{\Omega}^{\rm sym}&=\tfrac12 W_1
      =\gamma L_c\mathcal C_R+o(1),\\
 c\delta_R&\le N_{\Omega}^{\rm sym}\le C\delta_R
                    \qquad\text{在轴向落差的接触记录上}.              \tag{2}
 \end{split}
$$
第一条真空等号是有限格距上的恒等式。确实，把下磁端、上磁端分别接到同侧切层，两个取向之差给 $\langle\Phi_f,B_x\Phi_g\rangle$。把两磁态分别再经 $T$，两条腿均跨过一格，交换两端后，第二笔交叉配对恰为 $-\langle T\Phi_f,B_x T\Phi_g\rangle$。它们相加正是原单位格距四点的两项 Wick 差；两实际自旋的额外局部配对逐面元相消。整面经典系数取自[固定错位下的原配对](fixed-shift-spectrum.md)，记录尺度下界见[有序磁端的整面比较](ordered-cut-pair.md)。若只在单独 $K_1$ 投入真空，读数会不同；若在 $(T-1)$ 中投入真空则它严格为零。

在同一批记录上，单独 $B_x$ 和 $TB_xT$ 的带符号整面和（各含 $\gamma R$）都在 $[c\chi_R/R,C\chi_R/R]$。它们分别是[两条跨层有序磁腿的完整行和](cut-cluster-routing.md)中的 $U$ 与 $V$，该文轴向落差估计分别适用。由 $\chi_R\gtrsim R^{4/3}$，两读数各自发散。于是按 (1) 对称后，两份实际中间真空幅度的差精确落在 $\Theta(\delta_R)$；即便 $\delta_R\to0$，在这一自身尺度的下界仍成立。设原余项为 $\mathcal D_R=\mathcal C_R-rN_1$，(2) 给 $rN_{\perp}^{\rm sym}=\mathcal C_R-\tfrac r2 W_1-\mathcal D_R$。原仓界 $2r\gamma L_c<1$ 使 Ward 匹配所需的这个非真空部分超过接触的一半。

## 整张切面上的偶能量矩抵消

记 $N_{s}(f,g)=\gamma R\sum_x\langle\Phi_f,K_s(x)\Phi_g\rangle$。已有的图比较使用近根避让上界 $\epsilon(cR)\to0$；在相同输入下，两方向平均给
$$
 \left|\tfrac12\big(N_1(f,g)+N_{-1}(f,g)\big)\right|
          \le C\delta_R\epsilon(cR).                                  \tag{3}
$$
确实，(1) 使 $N_{-1}(f,g)=-N_1(T^{-1}\Phi_f,T^{-1}\Phi_g)$。因有正缓冲，这两个外态只是将两个原窗向各自切层再移近一枚格步。与原磁态之差是 $R^{-1}$ 乘以紧支、光滑范数统一的外窗态。将双线性差展开，每项用[真实通量的整线避让证明 (2)](cut-avoidance-bound.md)：源权按绝对值取固定包络，整条纵线的轴键差望远镜仍逐对源端成立。费用是 $C(\chi_R/R)\epsilon(cR)$ 乘 $R^{-1}$，即 (3)。同一证明给出两方向各自整面穷尽的存在性。(3) 是 $\cosh H-1$ 在整张原切面上的带符号插入，因为等时 $M_xM_y-M_yM_x=0$。所以在全部尺度可在绝对 $o(1)$ 精度把原 $T-1$ 有向响应换成 $-\sinh H$ 有向响应；这消掉一个在高微观能量上指数增长的完整偶权。奇权剩余的阶一值、等价地 (2) 中真实非真空分量的定向偏差，尚需控制。

## 单格磁插入必占用的微观谱预算

记 $S=\sinh(2\beta_c),\ C=\cosh(2\beta_c)$，$r_1=\langle e^{-2\beta_c\sigma_0\sigma_n}\rangle$。在原柱的每个切向动量 $p$，取单层点自旋的 Fourier 和除以截面站数平方根，其转移谱测度记为 $\nu_p$。存在与柱宽、动量、磁窗都无关的 $0<\lambda_0<\Lambda_0<\infty,\ \eta>0$，使所有充分宽的偶周期柱都满足
$$
 \int_{\lambda_0\le -\log t\le\Lambda_0}(t^{-1}-t)\,d\nu_p(t)\ge\eta .
                                                                    \tag{4}
$$
这包括零切向动量。全格中 (4) 对几乎处处 $p$ 成立，经典极点留数因而满足严格的系数界
$$
               2\gamma L_c\le r_1-\tfrac12 S\eta.                    \tag{5}
$$
(4) 使用奇点自旋的真转移谱；它从原交叉配对可使用的预算中扣除一份与宏观尺度无关的微观量。

写 $m_j(p)=\int(t^{-j}-t^j)\,d\nu_p(t)$。已有的单格换序给 $m_1(p)=2r_{1,\rm cyl}/S$。[原一阶换序](flat-magnetic-estimate.md) 下式是两步的局部计算。令 $h_x=\sum_{z\sim_\parallel x}Z_z$，$g_\parallel=\langle Z_x Z_y\rangle$（$x,y$ 为层邻点）。对每个这样的 $x,y$，定义 $b_{xy}$ 为同一原柱中翻号五根键的配分函数比：三根是 $y$ 的层内键但除去 $yx$，另外两根从 $x,y$ 向下一格层伸出。高温展开或真自旋翻号权给 $0<b_{xy}\le1$。由平面对称性记作 $b$。则逐个动量有
$$
 m_2(p)=2(C/S)m_1(p)+{2\over S^2}\langle\sinh(2\beta_c Z_x h_x)\rangle
       -{4\over S}(\cos p_1+\cos p_2)b .                              \tag{6}
$$

为核对，令 $Q_x=X_x Z_x$, $U_x=DQ_xD^{-1}$, $V_x=D^{-1}Q_xD$，并取 $A_x=T Z_x T^{-1}=(C Z_x+U_x)/S$。$A_y^*=(C Z_y-V_y)/S$。$m_2$ 是 $\langle[A_x,A_y^*]\rangle_\Omega$ 的相对格位 Fourier 和，因两个次序分别给逆二步和正二步。在 $x=y$，含一个 $Q$ 的交换子贡献 $2(C/S)m_1$，而 $[U_x,V_x]=-2\sinh(2\beta_c Z_xh_x)$。层邻点 $x\sim y$ 时，仅余
$$
 [U_x,V_y]=2S\,e^{\beta_c(Z_xh_x-Z_yh_y)}X_xX_y.
$$
其余站对交换子为零。在 $T\Omega=\Omega$ 的自旋和中，以 $s^{xy}$ 表示同时翻转 $x,y$。$\Omega(s^{xy})/\Omega(s)$ 可用 $D(s^{xy})/D(s)$ 乘条件于 $s$ 的两个法向键翻号权均值表示。乘上式中的对角因子，恰剩 $y$ 处除 $yx$ 外的三根层内键与两根法向键的翻号权；期望即为 $b$。四个层邻点求和给 (6)。这些式子在有限柱上均为精确恒等式。

在无限宽极限中 $g_\parallel$ 与法向最近邻 $g_n$ 都趋于同一个 $g$。$r_1=C-Sg$。四个邻自旋展开给
$\langle\sinh(2\beta_c Z_xh_x)\rangle\ge 4C^3 Sg+4CS^3 g^3$：最后一项用 GKS 将三项 $Z_x Z_{z_i}$ 的乘积从下盖为 $g^3$。在指定最近邻键外保留绕过它的四个不交三步侧路，GKS 和串并联消元给 $g\ge G_*(v)$，其中 $v=\tanh\beta_c$，
$$
 G_*(v)={ (1+v)(1+v^3)^4-(1-v)(1-v^3)^4
              \over (1+v)(1+v^3)^4+(1-v)(1-v^3)^4 }.
$$
因此 (6) 给 $\liminf_{\rm width}\inf_p[m_2(p)-2m_1(p)]$ 的下界
$$
 {4(C-S)C\over S^2}
 +{8C^3-4(C-S)\over S}\,G_*(v)-{8\over S}
 +8CS G_*(v)^3>1/40 .                                                \tag{7}
$$
此标量下界甚至对全部 $0<v<1$ 成立。$v\le3/20$ 时，$(C-S)C-2S\ge(1-3/20)/(1+3/20)-2S(3/20)>1/10$，已由前项与负项给足下界。$v\ge1/2$ 时，$C\ge5/3,S\ge4/3,C-S\le1/3,G_*\ge1/2$，第二项盖过负项，末项超过一。中段的完整有理数检验如下。$G_*,C,S$ 都随 $v$ 递增，$C-S$ 递减，故每个被检验数是整个小区间上的下界。
```python
from fractions import Fraction as F

def S(v): return 2*v/(1-v*v)
def C(v): return (1+v*v)/(1-v*v)
def d(v): return (1-v)/(1+v)
def G(v):
    a, b = (1+v)*(1+v**3)**4, (1-v)*(1-v**3)**4
    return (a-b)/(a+b)

for i in range(3000, 10000):
    l, u = F(i, 20000), F(i+1, 20000)
    lower = (4*d(u)*C(l)/S(u)**2 + (8*C(l)**3-4*d(l))*G(l)/S(u)
             -8/S(l) + 8*C(l)*S(l)*G(l)**3)
    assert lower > F(1, 40)
```
由 (7)，充分宽柱上 $m_2-2m_1\ge1/50$。同时 $m_3(p)\le C_3$ 一致：它是 $[T^2 Z_x T^{-2},T^{-1}Z_yT]$ 的真空期望的相对格位 Fourier 和；两步和一步共轭都仅扩固定圈且范数一致有界，远站的交换子为零。置 $w=t^{-1}-t$, $u=t^{-1}+t-2$。于是 $m_2-2m_1=\int wu\,d\nu_p$，$m_3=\int w(t^{-2}+1+t^2)d\nu_p$。$H<\lambda_0$ 对前一矩的贡献至多 $2(\cosh\lambda_0-1)m_1$，$H>\Lambda_0$ 至多 $e^{-\Lambda_0}m_3$。先选固定小 $\lambda_0$、大 $\Lambda_0$，使各尾小于 $1/200$；余带的 $u$ 有固定上界，由此得 (4)。向无限格过渡时，对非负连续动量测试用闭带在 $t$ 中的上半连续性，或用稍宽带的连续上盖，保持同一正下界。$m_3$ 还保证 $m_1$ 的逆幂尾一致可积。

在零切向动量，$t^h(1-t)\le t^h w/2$。对 (4) 的带内再用 $t^h\le e^{-\lambda_0 h}$，原整层二点差因此至多 $r_{1,\rm cyl}/S-(1-e^{-\lambda_0 h})\eta/2$。逐点层差非负；按[原层差与 $L_c$ 的关系](fixed-shift-spectrum.md)，先取切向有界窗和无限柱宽，再平均 $R\le h<2R$ 并扩大切向窗，所得左极限为 $L_c/2$。这证明 (5)。特别，若原 Ward 匹配，(2) 的真实非真空部分须在接触正下界尺度承担至少 $1-rr_1/2+rS\eta/4$ 倍接触（加 $o(1)$）。这份严格改进来自 (6) 的实际一层局部插入，仍未定出非真空部分的全部有向量。

## 整个配对缺额中的实际微观能带

可在原来错开 $1.5q$ 的磁窗上计算上述非零预算的一项有向读数。取[原窗的切向与法向乘积分解及谱公式 (4)](flat-magnetic-estimate.md)，写 $F(t)=\sum_{j\ge dR}b_j t^j$，$b_j\ge0$，$\widehat u(p)$ 含切向源权与磁归一化，令 $H_F(p)=\int tF(t)^2d\nu_p$。外态接触的有号权是 $dC_R(p)=R\sin p_1\sin(3Rp_1/2)|\widehat u(p)|^2 H_F(p)\,dp_*$。以下 $t,l,s$ 都是单个格步的转移本征值。

定义有限正测度 $\rho_p(dt)=(1-t)d\nu_p(t)$。它有连续到 $p=0$ 的弱延拓，因为它的第 $j$ 个幂矩等于 $G(x,jn)-G(x,(j+1)n)$ 沿切面坐标 $x$ 的 Fourier 和（这里 $G(x,jn)$ 表示点 $x+jn$ 的二点函数）。对每个固定 $j$，这一非负层差可和，且在 $|x|>2(j+2)$ 有 $C(j+1)/|x|^3$ 的上界，[整层差的空间尾与极限](fixed-shift-spectrum.md)。故每个矩的 Fourier 和连续，总质量一致有界；多项式在 $[0,1]$ 上稠密，得所述延拓。$p=0$ 的矩恰是整层差 $M_j$，于是 $\rho_0(\{1\})=\lim_j M_j=L_c/2$。上节的 $m_3$ 上界还说明 $t<\varepsilon$ 对 $m_1$ 的贡献至多 $C_3\varepsilon^2$。借此将 $m_1=2r_1/S$ 的等式从几乎处处的动量连续延拓至零动量，包括 $t=1$ 的层差原子。按 $2\gamma=S/2$ 得精确恒等式
$$
      r_1-2\gamma L_c
        =2\gamma\int_{(0,1)}{1+t\over t}\,d\rho_0(t).               \tag{8}
$$
特别，(4) 保证右边在一个固定微观带上有严格正的份额。$\rho_0$ 在 $t=1$ 的原子是先对层差取零动量极限所得；有限柱真空的自旋奇矩阵元为零。

令 $0\le h\le1$ 连续且紧支于 $(0,1)$，等于一的区域可覆盖 (4) 的固定带，置 $m_h(p)=\int h(t)(1+t)t^{-1}d\rho_p(t)$。以下从全部配对缺额 $r_1\mathcal C_R-W_1$ 精确抽出一个分量。对两份真实点自旋谱 $d\nu_p(l)d\nu_p(s)$ 记
$$
 D_F(l,s)=\tfrac12\{(l^{-1}-l)sF(s)^2+(s^{-1}-s)lF(l)^2
                                  -2(1-ls)F(l)F(s)\}.
$$
$D_F\ge0$ 由 $F$ 单调，见[两磁腿的谱不等式](flat-magnetic-estimate.md)；它的 $2\gamma$ 倍积分就是 $r_1H_F-H_{\rm pair}$。给该核乘以权 $h(l)(1-h(s))+h(s)(1-h(l))\in[0,1]$，再照原物理接触乘回 $R\sin p_1\sin(3Rp_1/2)|\widehat u|^2dp_*$，仍保留 $2\gamma$，记所得有号响应为 $E_{R,h}$。那么
$$
                    E_{R,h}=2\gamma m_h(0)\mathcal C_R+o_h(1).       \tag{9}
$$
在 (4) 的带上取一的 $h$ 使 $m_h(0)\ge\eta$，因此这项在两种经典留数分支的非零接触尺度上都严格为正且为阶一。

为证，把对称积分改成 $h(l)(1-h(s))$ 与括号内三项之积。在第一项，去掉 $1-h(s)$ 给 $m_h(p)H_F(p)$，所引入的 $h(s)F(s)^2$ 具有指数小的法向缓冲因子。另外两项含至少一份 $h(l)F(l)$，同样有此因子。计入原权后误差仍是 $O(R^{C}e^{-c_hR})$：窗及切向 Fourier 权至多多项式增长，$h$ 支撑上的 $\nu_p$ 质量由 $m_1$ 一致上盖，$m_1$ 本身有界；在第三项中余下可能无界的 $\nu_p([0,1])$ 可对 $p$ 积掉，其总积分为单自旋范数平方一。定 $h$ 时 $m_h(p)$ 由上述弱连续性在 $p=0$ 连续。$dC_R$ 的总变差一致有界，且离开 $p=0$ 的任一固定邻域的总变差趋零：用 $R|P_1|$ 作用在有法向缓冲的外磁态，再用[其余动量的固定阶矩界](cut-transfer-cone.md)。故把 $m_h(p)$ 换成 $m_h(0)$ 产生 $o_h(1)$，得 (9)。

取 $h_k\uparrow1$ 于 $(0,1)$。由 (8)、(9)、$|\mathcal C_R|\le C$ 及 $W_1=2\gamma L_c\mathcal C_R+o(1)$，
$$
 \lim_{k\to\infty}\limsup_{R\to\infty}
       |r_1\mathcal C_R-W_1-E_{R,h_k}|=0 .                            \tag{10}
$$
至此原余项 $\mathcal D_R=(1-rr_1)\mathcal C_R+r(r_1\mathcal C_R-W_1)-rN_{\rm conn}$ 的中项在全部固定错位磁窗上有逐能带的有向解释。此中项来自真实点自旋谱对交叉配对的完整缺额，区别于 (2) 对完整物理剪切的中间偶态投影。仍需估计的 $N_{\rm conn}$ 是同一单位切面物理四点的全连通差。
