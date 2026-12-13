# 给定旧壁以后，内壁得分的一致指数矩

承接[内壁得分](wallscore.md)。设 $X$ 为题定模型的一条实际非固定快速支，短距固定端 $Q$，首能级 $d<2$，$a=3-d>1$。以下重点是 $3/2\le d<2$，低于三半时同样证明仍适用。令 $\lambda=e^{as}/a$，$P(\lambda)$ 为短距磁幅匹配的场律，$P(0)=Q$。在单位开立方 $D$ 给定全部旧壁 $\mathcal C$，读每轴 $b$ 等分的内壁，$b\ge2$ 固定。联合资料为 $\mathcal G_b$，内壁条件核为 $K_\lambda$，旧壁边际为 $\rho_\lambda$。沿用内壁稿的候选前提，另用 t16w [严格自由壁臂 (1)](../../20261211-conformal-locality/surface/arm.md)及下文的定位输入。

记 $U_\lambda=U_{\lambda,b}$ 为对 $\lambda$ 的条件得分，零端取固定点投影差 $U_b$。任取 $L<\infty$，以下常数可依赖 $X,b,L$。对 $0\le\lambda,\tau\le L$ 有
$$
 \boxed{\begin{aligned}
  E_{K_\lambda}\exp(t U_\lambda)&\le\exp(C t^2),\qquad t\in\mathbb R,\\
  E_{K_\tau}\exp\left[
        c\left(\frac{\log(dK_\lambda/dK_\tau)}{\lambda-\tau}\right)^2
                       \right]&\le C\qquad(\lambda\ne\tau).
 \end{aligned}}                                                     \tag{1}
$$
上盖一致于几乎所有旧壁记录，例外集可依赖参数。第一行用点插入投影代表，作概率导数只需几乎处处。第二行若把两核换为旧壁边际，分母换为 $|\lambda^\eta-\tau^\eta|$ 仍成立，其中 $\eta=\nu/a$，$1<\nu<\min(a,2\alpha)$，$\alpha>1/2$ 是滑动磁幂下界。关键是第一行和条件核的第二行完全没有损失参数幂。没有在 $d\ge3/2$ 对未投影的体积分使用指数矩。

## 1　两种贴壁估计

令 $\Xi_\lambda(x)=e^{-as}\Theta_s(x)$，零端取 $O_Y(x)$。按 t16w [外代表 (2)](../../20261211-conformal-locality/local/point.md)，在距 $x$ 为 $r$ 的薄壳用 $F_r(x)$ 代表这个插入。对 $0<r\le C_b$ 有
$$
  \|F_r(x)\|_\infty\le C r^{-d},\qquad
  E[F_{r/2}(x)-F_r(x)\mid\mathcal E_{2r}(x)]=0,                    \tag{2}
$$
$\mathcal E_{2r}(x)$ 是半径 $2r$ 球外资料。本节期望按同一份 $P(\lambda)$。上盖先用 $w(u)\lesssim u^a$ 取得半径 $r/4$ 代表的二次上盖，再用距离有固定比例的相对混合投影到 $r$ 球外。固定点用本征态的有界代表。可只用可数二幂半径并平移，薄壳可读于半径 $2r$ 以内。

**给定旧壁后的远影响。** 若 $x$ 到最近外壁的距离在 $[u,2u)$，$F$ 支于 $B(x,u/4)$，$H$ 是 $D$ 内距 $x$ 至少 $h$ 的附加资料，则
$$
  |E[F\mid\mathcal C,H]-E[F\mid\mathcal C]|
       \le C \|F\|_\infty \min(1,(u/h)^p),\qquad p>1 .               \tag{3}
$$
原格固定整个立方壁后，内图只带共同实场。按 t13s [极端交叉比](../../20261211-tangent-uniqueness/box/posterior.md)，两端影响由去掉实场并把两端分别并站的相关上盖。内图包含在最近外壁的内侧半空间。补全该半空间，把内端扩大到贴壁半宽 $C u$ 的半盒，远端改为半宽 $c h$ 的侧顶壁，由严格自由壁臂得到 (3)。$h/u$ 有界时用平凡界。

传到真迹时，t13s [立方壁 (1)](../../20261211-tangent-uniqueness/fk/sharp.md)给立方壁的任意薄邻域交资料恰为线性迹。用 05 [紧集定位](../../20261211-ising-c4-05/globe/local.md)和[强预测 (3)](../../20261211-ising-c4-05/globe/germ.md)末段的二次矩论证，完整微观立方壁给出的固定有界连续体柱预测强收敛。具体地，任何联合极限对全体场的投影只读线性迹，且格壁能均方读出固定线性迹，故该投影是极限柱的迹预测；以预测和原柱的配对计算预测的二次矩就有等号。因此 (3) 的格点版可乘以旧壁和远端上的非负柱传极限，再由单调类及有界逼近得到 (3)。附加的内壁资料先离开棱边、用内侧薄层逼近，再穷尽。边线不增加线性迹资料。

**一批小壳的差。** 取一组中心 $A_r$，距 $\partial D$ 至少 $8r$，且在固定有限组面宽 $C_b r$ 的邻域内。则
$$
  \log E\left[\exp\left(t\int_{A_r}(F_{r/2}(x)-F_r(x))\,dx\right)
                           \,\middle|\,\mathcal C\right]
                  \le C t^2 r^{4-2d}.                              \tag{4}
$$
用边长 $r$ 的小立方切开，至多 $C r^{-2}$ 枚。每项绝对值至多 $C r^{3-d}$，给定其 $2r$ 邻域外的全部资料后均值为零。这里邻域可取本项全部中心的半径 $2r$ 球的并。按有限种颜色使同色邻域互离。对每色用 (2) 依次取条件期望，每一步都可以保留旧壁，由 Hoeffding 得上盖，再以条件 Hölder 合并各色。若先对积分作 $\mathcal G_b$ 投影，按 Jensen 仍有同一界。这个证明不要求在给定旧壁后对偶读数仍有两倍磁幂。

## 2　两面交线的代价

以 $\Sigma$ 表所有新面，$h(x)=\operatorname{dist}(x,\Sigma)$。按旧壁距离 $[u,2u)$ 分二幂带。在每带先用半径 $r_0=u/16$ 的代表，计算它在 $\mathcal G_b$ 与 $\mathcal C$ 上的投影之差。由 (2)–(3)，这一带积分差的上确界至多
$$
   C u^{-d}\int_{\{u\le\operatorname{dist}(x,\partial D)<2u\}}
                        \min(1,(u/h(x))^p)\,dx
                 \le C_b u^{2-d}.                                  \tag{5}
$$
事实上与所靠外壁平行的新面，在 $u\ll1/b$ 时距此带有固定正距；对垂直的新面，沿法向积分 $\min(1,(u/h)^p)$ 代价至多 $C u$。其余有限带放大常数。此处用了真实自由壁臂；只用体磁臂，会把阈值降到 $1+\alpha$。

若新面离得太近，初选的 $F_{r_0}$ 尚不能代表点插入对 $\mathcal G_b$ 的配对。逐次追加 $F_{r/2}-F_r$ 直至 $4r<h(x)$，亦即将每个相邻半径差只在 $r\le r_0$、$h(x)\le4r$ 的位置加进来。其旧壁投影为零。合并所有 $u$ 中具有同一个 $r$ 的中心，正好可用 (4)。更小半径不再改变新壁投影。按[内壁稿 (1)](wallscore.md)，所得就是 $U_\lambda$。严格地可先将所有距任一壁小于 $\epsilon$ 的中心剔除，以上估计对截断仍成立，极限由投影的二次收敛确定。

(5) 的全部和为有界条件中心量。其余各份条件次高斯上盖的平方根之和至多 $C\sum_r r^{2-d}<\infty$。用条件 Hölder 和沿子列条件 Fatou 得 (1) 第一行。

对 $\mathcal C,\mathcal G_b$ 的无条件得分，近区积分以同样办法估计，先在固定大球上取半径一的有界代表，再仅在距所读面不超过 $4r$ 的地方加相邻半径差。这里 (4) 去掉旧壁条件和距旧壁要求即适用。远区用[内壁稿第 5 节](wallscore.md)的 $C\lambda^{\eta-1}$ 确定上盖。因此在 $\lambda^\eta$ 参数中，两份联合或边际得分都有共同的无条件次高斯上盖。

## 3　条件路径及似然尾

为说明为何可在同一条旧壁样本上沿参数积分，写 $p_v$ 为联合或边际相对零端的密度，$v=\lambda^\eta$。由内壁稿第 5 节，取一次范数绝对连续的密度版本，逐样本也绝对连续，$p'_v=p_v S_v$，$S_v$ 是本参数的得分。上一节给
$$
             \int_0^{L^\eta}p_v\exp(c S_v^2)\,dv<\infty
                          \quad\text{零端几乎处处}.
$$
从 $p_0=1$ 起，在首次变零前有
$|S_v|\le C(1+(-\log p_v)_++p_v\exp(c S_v^2))$。
对 $-\log p_v$ 用 Gronwall，得整段上 $p_v$ 不碰零，最小值逐样本严格正。联合密度的绝对连续性还可对旧壁作 Fubini，得到几乎每份旧壁下对内记录一次范数的绝对连续性。相除并改回 $\lambda$ 后，条件核的对数导数为 $U_\lambda$，采用 (1) 第一行。这里允许用全段统一的条件核版本。翻号对称可将各密度和得分取为整体翻号偶。

给出从得分到密度比的细节。对一条概率路径 $\mu_v$，若对数导数有共同次高斯尾，任一事件 $A$ 的概率 $m(v)$ 满足
$$
   |m'(v)|\le C m(v)\sqrt{\log(2/m(v))}.
$$
这由平方的指数矩和事件内的 Jensen 得到。因此 $\sqrt{\log(2/m(v))}$ 是一致 Lipschitz 的，零概率事件由等价性略去。可同时用于全部事件，因为在一次范数下有概率密度导数。写 $R=d\mu_v/d\mu_w$，$\delta=|v-w|$。对 $\log R>u$ 的事件，两端概率比至少 $e^u$，故若在 $\mu_w$ 下概率为 $m>0$，有 $u\le2 C\delta\sqrt{\log(2/m)}$。对 $\log R<-u$ 同理由两端平方根之差得到 $u\le 2C\delta\sqrt{\log(2/m)}+C^2\delta^2$。这给出 (1) 第二行及旧壁版本。

以下推论供[固定倍率比较](renorm.md)使用。写 $\ell=\log(dK_\lambda/dK_\tau)$，$\delta=\lambda-\tau\ne0$，$v_{\tau,\lambda}=E_{K_\tau}(\ell/\delta)^2$。则
$$
 \begin{aligned}
  &0\le v_{\tau,\lambda}\le C,\qquad
       \int v_{\tau,\lambda}\,d\rho_\tau\longrightarrow c_b
                           \quad (\lambda,\tau\to0),\\
  &\log E_{K_\tau}e^{h\ell}
       =\tfrac12 h(h-1)\delta^2 v_{\tau,\lambda}+O_H(|\delta|^3),
                         \qquad |h|\le H .                         \tag{6}
 \end{aligned}
$$
第二行是由 (1) 作三阶余项估计，并用 $E_{K_\tau}e^\ell=1$ 消去一次项。正规化乘 $e^{h\ell}$ 后的新核与原核的总变差为 $O_H(|\delta|)$。

为证第一行，取 $\mathcal G_b$ 上零端作公共底律。由[内壁稿 (1)](wallscore.md)及密度趋一，$U_u\to U_b$ 在底律下依概率成立。联合无条件得分的上盖及本节的密度比界给出不同参数的联合密度比在任一固定阶下有共同矩上盖。故由 (1) 和 Hölder，$U_u,U_b$ 在 $P(\tau)$ 下四次矩一致有界，从而 $E_{P(\tau)}|U_u-U_b|^2\to0$，当 $\max(u,\tau)\to0$。而 $\ell/\delta$ 是 $U_u$ 的区间平均，$E_{P(\tau)}U_b^2\to c_b$。得 (6)。这里没有要求两参数有固定倍比。

