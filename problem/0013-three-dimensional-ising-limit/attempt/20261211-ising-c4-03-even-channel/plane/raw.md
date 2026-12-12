# 一次标记的对角接触项

使用 [切向真空项](tangent.md)、[伸缩接触差 (2)、(5)](exchange.md)、[两端分部积分 (3)](chain.md) 的记号和全部输入。这里 $T(q,t)=\int q(x)T_{33}(x,t)d^2x$。另用 ising-c4-05 [带外部权的分块](../../20261211-ising-c4-05/energy/block.md) 与 [高度积分](../../20261211-ising-c4-05/energy/profile.md)。以下为候选条件证明。

## 结论

固定光滑紧支速度或仿射速度 $v$，光滑紧支面窗 $\phi$。$\Phi$ 是有限组预测 $u_i$ 和原始面窗 $m_j$ 的有界 Lipschitz 函数。令 $\chi$ 是光滑径向截断，在单位圆内为一、二倍圆外为零。置
$$
 \begin{aligned}
 q_{y,\varepsilon}(x)
     &=\chi((x-y)/\varepsilon)
               (v(x)-v(y))\cdot(x-y),\\
 J_{t,\varepsilon}
     &=\lim_{h\downarrow0}d_1(h)\int\phi(y)\,
           E[\Phi\,\Gamma_\xi(B_h^y,T(q_{y,\varepsilon},t))]d^2 y .
 \end{aligned}
$$
$d_1(h)=a_1/E w_h$ 同 [两端稿](chain.md)。有
$$
   \boxed{\quad
      \lim_{\varepsilon\downarrow0}\limsup_{t\downarrow0}
       \left|J_{t,\varepsilon}
          -\tfrac12 q_X(t)\,E[\Phi\,\xi(\phi\,\operatorname{div}v)]\right|
               =0 .\quad}                                         \tag{1}
$$
$q_X(t)$ 是 [磁腿标定 (2)](exchange.md)，未要求它收敛。对固定 $t,\varepsilon$，上式所用的 $h$ 极限由 [单标记 (1)–(4)](../mark.md) 或 [测度强收敛](../curve.md) 给出。固定高度时应力权 $q_{y,\varepsilon}$ 在水平紧集可按统一壳上界以有限个分离变量项逼近，每项的预测与标记比有连续版本。也可先用 $h$ 的上下极限，下文误差相同。

## 一枚距离档

固定 $y$ 在测试紧集内。记 $q$ 支在距 $y$ 为 $a$ 的固定倍率环带，$\|q\|_\infty+a\|\nabla q\|_\infty\le C a^2$，$t\lesssim a\ll1$，另允许 $t\asymp a$ 时支撑在半径 $C a$ 的整个面片。设 $h\ll a$，$V=\Gamma_\xi(B_h^y,T(q,t))$。以下 $\Phi^{>s}$ 表把全部坐标换为给定 $s$ 孔外的预测、及去掉同一孔内的面磁窗。取 $p>1$ 不超过壁臂指数，且 $p<2-\beta$。有
$$
 \begin{aligned}
 d_1(h) E[|V|\,|\Phi-\Phi^{>Ka}|]&\le C g(a) a^p,\\
 d_1(h)|E[V W]|&\le C (t/a)\,g(s) E|W|,
                 \qquad Ka\le s\le s_0 .                           \tag{2}
 \end{aligned}
$$
第一式 $K$ 为固定大数，第二式 $W$ 是 $s$ 孔外的面读数。两式用途不同。第二式对已平均的配对取绝对值，保留 $t/a$ 因子。

为第一式，在原格把 $B_h^y$ 投到半宽为 $a$ 固定小倍的侧顶面，减去最小值，除以振幅 $U$，得到有界读数 $B_*$。因为应力小格都与该半盒分离，$V=U V_*$，$V_*=\Gamma_\xi(B_*,T(q,t))$，这里先用应力的有界块替身。由 [贴壁平方估计](../../20261211-ising-c4-05/second.md) 中的振幅比较及相应的磁一阶矩，
$$
    EU\asymp (h/a)g(a)/g(h),\qquad
    E[U|\Phi-\Phi^{>Ka}|^2]\le C a^{2p} EU .                       \tag{3}
$$
首项也可直接将振幅与给定面后 $B_h^y$ 对另一正磁参考窗 $B_{c a}^y$ 的条件协方差比较，平均该协方差是整格二点镜像差，按轴向凸性和固定倍率比较得出。对非单站的窗振幅，下盖用同一参考窗先作远处清洁有界预测，其协方差受振幅控制，或用递增的各单站预测同时在全正、全负壁取极值。第二式对预测变量来自固定底面壁臂给出的 $O(a^p)$，对去孔磁窗按 [混合单端稿 (3)](../boundary.md) 在 $a$ 单位下的一次标记二次矩，得 $C a^4g(a)^2$。$U$ 与参考协方差的比较只需固定倍数，转格极限前可换回光滑窗。

按 [带外部权 (1)](../../20261211-ising-c4-05/energy/block.md)，把权选为 $U$，在 $a$ 单位下对每个贴面小格系求和，再用 [远面投影稿 (2)](../../20261211-ising-c4-05/energy/profile.md) 的守恒积分得
$$
                      E[U |V_*|^2]\le C a^2 EU .
$$
更确切地，在高度 $\tau\ll a$ 的层，带权平方根上盖为 $C a(\tau/a)^{\kappa-1}(EU)^{1/2}$，用于 $\nabla q$ 再付 $1/a$。在 $\tau\asymp a$ 时只需固定个格。积分后的带权上盖可先对有限个层的和用 Minkowski，再作层极限。格上传递可在每层把左侧写作 $E[|V|^2/U]$，$U$ 换成上述固定正窗协方差，固定 $h,a$ 下有逐图样正下界。故只用 [整面强收敛](../../20261211-tangent-uniqueness/fk/sharp.md) 即可，得到连续场上的同一组估计。带权 Cauchy 及 (3) 证明 (2) 第一行。

第二行利用镜像和 $W$ 在面上，得到
$$
      E[W V]=\tfrac12 E[ W(B_h^y-\theta B_h^y)
                              (T(q,t)-T(q,-t))].
$$
在 $t\ll a$ 时，对两次应力使用远离 $B_h^y$ 邻域及 $W$ 的共同壳。由 [点插入导数](../../20261211-conformal-locality/local/point.md)，差读数上界为 $C t$，这里点态上盖 $C t a^{-4}$ 乘面积 $O(a^2)$ 和权上盖 $O(a^2)$。在 $t\asymp a$ 时取正、负高度分离壳也得 $C a\lesssim t$。再把第一括号在给出底面及半宽为 $a$ 小固定倍的完整壁后作预测，所得读数仅用局部和底面，绝对值至多 $C U$。于是两个括号的联合读数位于半径 $O(a)$ 内，翻号奇，一次范数至多 $Ct E U$。用 [全格相对混合](../../20261211-conformal-locality/field/base.md) 与 $W$ 配对多得 $g(s)/g(a)$，乘回 $d_1(h)$ 就得 (2) 第二行。先在格上对任意有界分离壳作右侧磁窗的替换与估计，再传给固定尺度的连续读数即可；若只在连续场操作，也可将振幅上界先对真实面与立方壁的有限柱测试传递。

## 把乘子推到同一孔外

取 $\varepsilon\ll\delta\ll1$，$t\ll\varepsilon$。将 $q_{y,\varepsilon}$ 按距离 $a$ 分割到 $a\asymp t$，末档合并成整个小圆盘。对每档，先将乘子换为 $\Phi^{>Ka}$，再按二幂望远镜到 $\Phi^{>\delta}$。每档的第一次费用按 (2) 至多 $C a^{p-\beta}$。对 $Ka\le s\le\delta$ 的外部差，$E|\Phi^{>s}-\Phi^{>2s}|\le C s^p$，故此后每档总费用至多 $C(t/a)\delta^{p-\beta}$。终点可取一个与前半径可比的 $\delta$。因为 $\sum_{a\gtrsim t} t/a$ 一致有界，全部替换费用为 $O(\delta^{p-\beta})$，对 $t$ 一致。

记 $W_y=\Phi^{>\delta}$，先固定 $y$。在与 $W_y$ 配对时，$h\downarrow0$ 的一次标记现在恰为第一枚磁腿的普通法向导数，
$$
 \lim_{h\downarrow0}d_1(h) E[W_y\Gamma_\xi(B_h^y,T(q_{y,\varepsilon},t))]
   =\int q_{y,\varepsilon}(x)
         \langle W_y\,\partial_3 X(y,0)\, T_{33}(x,t)\rangle\,d^2x .
                                                                    \tag{4}
$$
只对磁腿求导，保持 $W_y$ 不变。由条件镜像，这里取的是 $B_h^y-\theta B_h^y$。设未缩小的正窗平均高度为 $\bar z$，则 $E w_h(y)=(2\bar z h/g(h))(a_1+O(h))$。用分离处位置导数及相同正窗，$2\bar z h/g(h)$ 同时在分子分母中消失。固定正的 $t,\varepsilon,\delta$ 时位置导数上盖对 $y$ 一致，故 (4) 可先对 $y$ 作积分。挖孔的各条件均值可取联合可测版本，例如在以 $y$ 为原点的坐标中使用同一个条件核与平移。

还需将 $E[X(y,0)W_y]$ 换回原来 $\Phi$。有
$$
       \int f(y) E[X(y,0)W_y]\,d^2y
                  =E[\xi(f)\Phi]+O_f(\delta^{p-\beta})              \tag{5}
$$
对任意光滑紧支面窗 $f$ 成立。用宽度 $l\ll\delta$ 的面磁平均逼近点。在 $l$ 尺度将 $\Phi$ 改用 $K l$ 孔外预测，二次 Cauchy 给误差 $C l^p g(l)$。再按 $s=Kl,\ldots,\delta$ 望远镜，每差为 $s$ 孔外的一次范数 $O(s^p)$ 的读数，和磁点的配对由磁混合上盖 $C s^p g(s)$。然后令 $l$ 趋零，原面磁平均积分收敛于 $\xi(f)$，$W_y$ 的远距离配对按 [磁点壳](../../20261211-conformal-locality/local/point.md) 取极限即得。特别，固定紧集内的 $E[X(y,0)W_y]$ 一致有界，按同一时间表从固定孔向内求和即可。

## 磁腿导数的径向系数

设 $u=x-y$，$r=(|u|^2+t^2)^{1/2}$。对 $r\ll\delta$ 有
$$
 \begin{split}
 \langle W_y\,\partial_3 X(y,0)\, T_{33}(x,t)\rangle
    &=-\partial_t M_{33}(u,t)\,E[W_y X(y,0)]
                         + O(\delta^{-C} r^{-4+\eta})
 \end{split}                                                       \tag{6}
$$
某个 $\eta>0$。这里 $M$ 取 [近面稿 (5)](exchange.md) 的球平均远腿矩阵。该稿的奇秩一展开可直接应用，内端固定半径 $O(r)$，外端距离至少 $\delta/2$，代价至多一个固定的 $\delta$ 负幂，来自滑动幂和尺度比。为取得导数，先让磁腿高度 $b$ 变动于 $|b|\le r/8$，参考矩阵变为 $M_{33}(u,t-b)$，参考球与该磁腿一起平移。未求导式余项为 $O(\delta^{-C} r^{-3+\zeta})$。两表达式的二阶导数至多 $C\delta^{-C} r^{-5}$。对第一项在半径 $r$ 的两壳取导数，翻号奇的联合读数先用磁混合到 $\delta/2$，抵消单磁场的 $g(r)$，第二项用矩阵及磁点导数即可。故用步长 $r^{1+\zeta/2}$ 的一次差商得所示误差。因 $W_y$ 读面，$E[W_y X(y,b)]$ 关于 $b$ 偶，在零点没有导数贡献。

乘 $q_{y,\varepsilon}$ 积分后 (6) 的总误差至多 $C\delta^{-C}\varepsilon^\eta$。将 $w_v$ 近对角换成 $\sum_{a,b}\partial_b v_a(y)u_a u_b$，误差用 $C |u|^3$ 和 $|\partial_t M_{33}|\le C r^{-4}$ 上盖，故总费用至多 $C\varepsilon$。由守恒，
$$
               -\partial_t M_{33}(u,t)=\sum_c\partial_{u_c}M_{c3}(u,t).
$$
水平分部积分并用 [近面稿一次速度](exchange.md) 的径向计算，
$$
 \begin{split}
    \int\chi(u/\varepsilon)\,u_a u_b[-\partial_t M_{33}(u,t)]\,d^2u
      &=-\int\chi(u/\varepsilon)
                      [u_b M_{a3}(u,t)+u_a M_{b3}(u,t)]\,d^2u
                   +O(t/\varepsilon)\\
      &=\tfrac12 \delta_{ab}\,q_X(t)+O(t/\varepsilon).
 \end{split}                                                       \tag{7}
$$
这里 $M_{a3}(u,t)$ 与该稿中的负高度值相反，故最终为正号。导数落在截断上的代价用了 $|M_{a3}(u,t)|\lesssim t |u|^{-4}$ 于 $|u|\gg t$。

合并 (4)–(7) 后，在 (1) 中的误差上盖为
$$
             C(\delta^{p-\beta}+\delta^{-C}\varepsilon^\eta
                         +\varepsilon+t/\varepsilon).
$$
先取 $\delta=\varepsilon^\theta$，$\theta>0$ 充分小，再按 (1) 的顺序送极限。由此得到的是有号弱接触项。它没有断言一次标记在小孔内的随机密度本身收敛成某枚磁场。
