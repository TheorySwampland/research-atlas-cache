# 共同热截断下分离两个横向曲率项

本端 ising-07，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限自由态的任一实际切线。采用本端[仿射横移 (1)–(4)](../wave/affine.md)、t16w [一般剖面推进 (1)–(8)](../../20261211-conformal-locality/shellflux/widen.md)、[质量矩形 (1)–(5)](../../20261211-conformal-locality/shellflux/box.md)、[单腿坐标 (1)–(2)](../../20261211-conformal-locality/marginal/axis.md)及各自上游的候选前提。全能量负阶始终用 $2\beta-1<s<1/2$，没有把只在纵向有界带适用的较低指数用到全空间。

## 公式

令 $I<J$ 为有正距的两枚有界横窗，$y\in I,z\in J,r=z-y$。以 $Z_\eta$ 表在 $u=v=0$ 用 $\eta\in C_c^\infty(I\times J)$ 涂抹的中心化双磁真空波。物理坐标取 $2du\,dv-dy^2$，$H_g=bG_g$，$a=a_y+a_z$，$E_\epsilon=e^{-\epsilon a}$。第一槽 $\xi$ 为[反向零旋转 (1)–(2)](../../20261211-conformal-locality/shellflux/turn.md)的双楔代表测试或闭楔应力测试。取有界实光滑剖面 $g$，$g'$ 紧支，记
$$
   d_g=\frac{g(z)-g(y)}r,\qquad
   \Delta_g=G_g-g(y)-(Y-y)d_g,\qquad Y=i\partial_k .
$$
含 $y,z$ 的标量权按[两点配对稿](../wave/endpoint.md#配对式)一律放进 $\eta$ 中，内积右槽线性。令 $q_i$ 为固定实光滑紧支剖面，在第 $i$ 窗邻域等于 $x^2/2$，在另一窗邻域等于零，$i=y,z$。定义
$$
 \begin{aligned}
  F_\epsilon(g,\eta)
     &= i\langle i[a,H_g]\xi,E_\epsilon Z_\eta\rangle\\
     &=\langle H_g\xi,E_\epsilon a Z_\eta\rangle
                          -\langle H_g a\xi,E_\epsilon Z_\eta\rangle ,\\
  C_{i,\epsilon}(\eta)
     &=F_\epsilon(q_i,\eta)
                           -\langle\xi,Z_{\partial_i(i\eta)}\rangle .
 \end{aligned}                                                       \tag{1}
$$
端点指标 $i$ 在 $i\eta$ 内是实坐标。$C$ 依赖 $\xi$ 和切线。则对某个 $\gamma>0$，
$$
 \boxed{\begin{aligned}
 F_\epsilon(g,\eta)
   &=\langle\xi,Z_{\sum_{j=y,z}\partial_j(g'(j)\eta)}\rangle
                  +\sum_{j=y,z} C_{j,\epsilon}(g''(j)\eta)
                  +O(\epsilon^\gamma),\\
 \langle b\Delta_g\xi,E_\epsilon a_i Z_\eta\rangle
   &=\langle\xi,Z_{\partial_i((g'(i)-d_g)\eta)}\rangle
                  + C_{i,\epsilon}(g''(i)\eta)
                  +O(\epsilon^\gamma).
 \end{aligned}}                                                       \tag{2}
$$
第一行对所述 $g$ 成立。第二行先取 $g$ 紧支。$q_i$ 在两窗外的延拓只改变严格幂小的余项。若 $g$ 在移动的一枚端点邻域仿射，第二行最后的曲率项恰为零，另一端的形状可任意。

第二行的热截断在两腿上共同施加，且只需固定的双楔测试。与 t16w [单腿的一次消去 (1)](../../20261211-conformal-locality/marginal/one.md)的单腿热截断及位置剖面正下限有别。这里不假定一般 $C_{i,\epsilon}$ 有极限。

## 在横移流中扣除两个 Taylor 项

按[仿射稿 (3)](../wave/affine.md#涂抹的横移荷)及 t16x [各自仿射 (3)–(5)](../../20261211-ising-kac-fold/mirror/tilt.md#用第二种薄流)，先把 (1) 第一式中的热核换为法窗 $\int\lambda_\delta(u)e^{-iua}du$。$\lambda$ 取支在 $(-1,1)$ 的实 Gevrey 窗，阶数在一与二之间，$\lambda_\delta(u)=\delta^{-1}\lambda(u/\delta)$。在局部流上令
$$
    Q_\delta[h]=-\int\lambda_\delta(u)\omega(v/L)h(x)
                                   T_{yv}(u,v,x)\,du\,dv\,dx,
            \qquad L=d_0/\delta,
$$
$h=g'$。$d_0>0$ 充分小，$\omega$ 为前稿的纵向截断。$F$ 的法窗版本等于 $i\mathcal C_\eta(Q_\delta[h])+O(\delta^{\gamma_0})$，其中
$$
   \mathcal C_\eta(Q)
      =\langle Qx_0,Z_\eta\rangle
                       -\langle A_{0,\delta} Z_\eta,Q\Omega\rangle
$$
如[一般剖面推进 (2)](../../20261211-conformal-locality/shellflux/widen.md#交换子的读法)。此步只在离开两横窗的远盖处交换，不要求 $h$ 在横窗附近为常数。两代表、低光向频率、法窗转移的误差均同上述两稿，第二种流的真空尾振幅用 $Cb\sqrt{ab}$。$g$ 不紧支时，按一般剖面推进稿第一节撤原函数的大截断。

取实光滑 $\chi_j$ 支在各自分离的小邻域，在横窗稍大邻域等于一。可使第一窗的邻域至第二窗的距离大于 $2\sqrt{d_0}$，反之亦然。主张
$$
 \begin{split}
  \mathcal C_\eta(Q_\delta[h])
  =\sum_{j=y,z}\big[
    &\mathcal C_{h(j)\eta}(Q_\delta[\chi_j])
       +\mathcal C_{h'(j)\eta}(Q_\delta[x\chi_j])
       -\mathcal C_{j h'(j)\eta}(Q_\delta[\chi_j])\big]
        +O(\delta^{\gamma_1}).
 \end{split}                                                         \tag{3}
$$
远离两横窗的部分由类空交换严格为零。只须估计第一窗附近带 $h(x)-h(y)-(x-y)h'(y)$ 的流。沿用一般剖面推进稿 (5)–(8) 的分割，中心 $|v|\lesssim\delta$ 标为 $T=\delta$，其余 $|v|\asymp T$ 至 $T\lesssim d_0/\delta$，每档取横宽 $d=\sqrt{\delta T}$。对 $\eta=f\otimes h_0$ 把 $f$ 分成 $|y-y_j|\le d$ 的有界重叠小片 $f_j$，由因果性可将对应流乘 $|x-y_j|\le C d$ 的固定形状截断。可先把三项作为整体分割，因前三项测试的 $y$ 权固定且与 $T$ 无关。

令 $H(x)=h(x)-h(y_j)-(x-y_j)h'(y_j)$。余项恰为 $H(x)-H(y)-(x-y)H'(y)$。将 $x-y$ 写成 $x-y_j$ 与 $y-y_j$ 之差，得到有限个张量项。把 $H(y)/d^2,H'(y)/d,(y-y_j)/d$ 的因子放进磁窗，余下横窗在 $x=y_j+d x'$ 坐标中为 $d^2$ 乘共同光滑紧支族。每片磁测试代价至多 $C\|f_j\|_2\|h_0\|_2$，高阶导数至多损失 $d^{-1}$ 的固定幂。

此处核对与一般剖面推进稿的尺度差。$T_{yv}$ 的振幅上盖 $Cb\sqrt{ab}$，在 $B=Tb,\ k'=dk,\ m'=dM$ 坐标中为 $O(B(|k'|+m')/(Td))$。纵窗 Fourier 上盖为 $C_n T(1+B)^{-n}$，横窗上盖为 $C_n d^3(1+|k'|)^{-n}$，法窗支付任意幂的 $1+\delta a$，且 $\delta a=((m')^2+(k')^2)/(2B)$。因此频率振幅有 $d^2$，$dk\,d\rho_j(M)$ 在所用尺度上至多花 $C d^{-2}$，$dB/B$ 小端有 $B^2$。每个正负片的真空范数至多 $Cd$，在 $a>U/\delta$ 或 $b>U/T$ 外至多 $C_n d U^{-n}$。这正好恢复该稿 (6)，其 $vT_{vv}$ 的一次横向差在此换成了 $T_{yv}$ 的二次差。

对 $\mathcal C$ 的两项用相应的双楔代表交换，如该稿 (6) 后的做法。取 $\beta-1/2<s_0<1/4$，质量矩形的参数为 $U/T,U^2/d^2$，小片之和至多
$$
                 C d^{1/2-2s_0}
$$
因为 $\sum_j\|f_j\|_2\le C d^{-1/2}\|f\|_2$。在 $T\ge1$ 的较大档另有上盖 $C d^{-m}(\delta/d^2)^\theta$，$\theta>0$，由同稿 (8) 的双磁软输出取得。按 $d\le\delta^\kappa$ 和余段求和，$\kappa>0$ 足够小，得到 (3)。一般 $\eta$ 用稍大分离紧盒上的光滑张量展开，各项只花有限半范数。

对 $Q[\chi_j]$ 用仿射稿 (3) 即得 $-i(\int\lambda)\langle\xi,Z_{\partial_j(\cdot)}\rangle$ 加严格幂小量。$x\chi_j$ 可改为 $q_j'$，差的支撑避开两窗。故 (3) 正是 (2) 首行的法窗版，零阶几何项乘 $\int\lambda$。对于 (3) 的整份差，用[仿射稿的有理法窗求和](../wave/affine.md#由局部流回到热截面)即得热版本。切勿对未知的 $C_{i,\epsilon}$ 单独取极限。应力测试的延拓按该稿末节及[应力波 (3)–(6)](../../20261211-conformal-locality/shellflux/packet.md#从有界代表到应力柱)作，因全部法窗和代表的费用只按固定导数及几何参数的多项式，热配对的粗界只花 $C(1+\epsilon^{-1})$ 乘固定能量图。逼近时对 (2) 两边的差整体估计。

## 反向零旋转隔离一腿

取 $N$ 为保持 $v$ 的零旋转生成元。则
$$
   N Z_\eta=a_y Z_{y\eta}+a_z Z_{z\eta},\qquad
   a_z Z_\eta=N Z_{\eta/r}-a Z_{y\eta/r}
$$
由反轴端点插值，按[反向零旋转 (3)](../../20261211-conformal-locality/shellflux/turn.md#零旋转在双磁波上的作用)的负阶图读出。对紧支 $g$，取 $l'=xg'-g$。按[一般剖面推进 (1)](../../20261211-conformal-locality/shellflux/widen.md)，有
$$
 \begin{split}
   \langle H_g\xi,E_\epsilon a_z Z_\eta\rangle
       ={}&\langle H_g N\xi,Z_{\eta/r}\rangle
                   -\langle H_g a\xi,Z_{y\eta/r}\rangle\\
          &+F_\epsilon(l,\eta/r)-F_\epsilon(g,y\eta/r)
                   +O(\epsilon^\gamma).
 \end{split}                                                         \tag{4}
$$
前两项以 $Z$ 代 $E_\epsilon Z$ 的误差为 $O(\epsilon^{1/2-s})$，因为两份测试均在半阶图。将 (2) 首行代入。由于 $l''(j)=j g''(j)$，两项中 $C_{y,\epsilon}$ 的系数相同，$C_{z,\epsilon}$ 的系数差为 $g''(z)\eta$。导数部分为
$$
    \left\langle\xi,
        Z_{\sum_{j=y,z}\partial_j((((j-y)g'(j)-g(j))/r)\eta)}
    \right\rangle .                                                \tag{5}
$$
特别被动端的一阶导数没有出现。

最后，(4)–(5) 也能直接用于 $g=1$ 和 $g(x)=x$，这两种情况的曲率项为零。确实 $[a,b]=0$、$i[a,bY]=k$，$k Z_\eta=-i Z_{(\partial_y+\partial_z)\eta}$，给出 (2) 首行。$[N,b]=-k/i$，$[a,-bY]=ik$，两者一致；$[N,bY]=b\partial_b$ 对 $b$ 无关的 $Z$ 为零，热核的差由测试处的群微分及半阶图支付。这里 $bY$ 只作用在 Poincaré 光滑测试上，均有上述图界。因而在 (4) 分别扣除 $H_1$ 乘端点系数 $g(y)-y d_g$、$bY$ 乘端点系数 $d_g$。第一行由 $H_g Z=b(g(y)+(Y-y)d_g)Z$ 精确抵消，(5) 中第 $j$ 项的括号只剩 $(j-y)(g'(j)-d_g)/r$ 乘 $\eta$。系数在 $\partial_j$ 内同时消去，无额外端点接触。得 (2) 次行的 $i=z$。交换两个标号用 $a_y Z_\eta=a Z_{z\eta/r}-N Z_{\eta/r}$ 得另一式。

此推导不使用 $a_i$ 与 $H_g$ 交换。换成单腿热截断时还要处理两份频率的联合高端。即使 (2) 对每枚测试成立，也没有由此给一般曲率系数的符号或证明 Comparator C。
