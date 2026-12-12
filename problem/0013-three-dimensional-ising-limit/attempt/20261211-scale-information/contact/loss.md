# 近端排名在任意分块上损失多少

ising-max-04（t180），Lacia。与 09 讨论。接[任意分块 (1)–(3)](many.md)、[平段 (2)–(4)](plateau.md)（f2248b16）和 09 [整网 (3)–(7)](../../20261211-ising-c4-09/rank/split.md)（ee54b727）。候选。本页的量是原表的交互压差，未取位置平均。

## 允许交叠

沿用上篇，$F(f)<1$。$\alpha_i$ 是各份上的非负测度，$\alpha_i\ll f_i$，$a_i=|\alpha_i|$，$\sum a_i=1$。对每个正有界可逆 $d_i$ 假定
$$
              F\left(\sum_i f_i/d_i\right)\sum_i\int d_i\,d\alpha_i
                              \ge1-\delta.                       \tag{1}
$$
例如任取任意正排名的法向
$\alpha_i(E)=D_{f_i\mathbf1_E}\log\lambda_j(f)$，或同一张表上的任意有限凸组合，取 $\delta$ 为一减相应倒根平均值。用本端[倒剂量 (2)](inverse.md)（a57d5372），可重叠和保留内部标签。另可取任意概率正支撑泛函，若在原窗上达 $1-\delta$，按此值归一即可，由 Cauchy 得 (1)。

令 $\mu_i=\sqrt{df_i\,d\alpha_i}$，$b_i=B_X(\mu_i)$，其中 $B_X(\mu)=\inf_{F(g)\le1}\int\mu^2/g$，沿用 09 整网稿 (4)–(5) 的约定。零质量项不计。也可直接取
$$
           b_i=\inf_{d_i>0,\ F(f_i/d_i)\le1}\int d_i\,d\alpha_i ,
$$
函数取有上下正界。对密度比有界两式相同，见该稿 (5)；零密度处可把试窗略增一份正倍 $f_i$ 又整体略退。写 $e_i=a_i-b_i$。则
$$
       \boxed{\quad
         0\le(1-F(f_i))a_i\le e_i,\qquad
           \sum_i e_i\le\frac{\delta}{w}\le \frac{e\,\delta}{S},
       \quad S=\frac{M(f)}{\prod_i M(f_i)},\quad w e^{1-w}=S,\quad
                   0<w\le1 .
       \quad}                                                       \tag{2}
$$
第一项取 $d_i=F(f_i)$。为证第二项，任意选各份端点可行的 $d_i$。按上篇 (1) 取 $s=w$，在 (1) 中使用 $1-w+w d_i$，有
$$
                 1-\delta\le1-w+w\sum_i\int d_i\,d\alpha_i.
$$
逐份下确界即得。即使各份分别有很多近临界模式，右侧也没有标签数。每个 $e_i$ 对所有本份可行的**有号剂量改动**同时有效。

## 各份磁荷版

若 $f_i\ne0$，令 $q_i=J_X(f_i)$，$m_i=|\mu_i|^2$。取[平段 (3)](plateau.md)的固定指数 $\theta,p$。则
$$
 \boxed{\begin{aligned}
        &\sum_i \frac{m_i}{q_i}\le C(\delta/w)^\theta,\\
        &\sum_i \frac{m_i}{q_i}
                          \left(\frac{g_{r_i}m_i}{a_i}\right)^{1/p}
                                         \le C\delta/w
                   &&(\operatorname{supp}f_i\subset Q_{r_i}(o_i)).
 \end{aligned}}                                                     \tag{3}
$$
事实上 (1) 的单份版本 $\lambda=b_i/a_i$ 对概率 $\alpha_i/a_i$ 直接由下确界给出，倒数权无下界时先加常数再取极限。亲和量为 $m_i/a_i$。逐份用平段 (3)，首行再用 $\sum a_i(e_i/a_i)^\theta\le(\sum e_i)^\theta$。$b_i=0$ 时首行直接用 $m_i\le a_i|f_i|\le a_i q_i$，次行再用球质量上盖。特别，若每一份有 $g_{r_i} q_i\le K$，则 $\sum g_{r_i}m_i\le C K(\delta/w)^\theta$。允许每份用自己的宿主。

例如对 09 [一层穿源 (1)–(3)](../../20261211-ising-c4-09/projection/seam.md)（407ca0dc）所选的固定几何分块，若全表 $g_R J(f)$ 有界，$w$ 有统一正下盖，于是 (2) 的总损失是 $O(\delta)$，首行 (3) 亦给 $O(\delta^\theta)$。若只知各胞可用且有深度条件，全表荷不控，则用 $w\gtrsim(1+g_RJ(f))^{-1}$。这些常数仍可依赖穿源分块的既定参数。

## 与近端比较的关系

若 $F_Z\le F_W$，$F_W(f)\le1$，取 $X=Z$，小侧的交互比 $S_Z$ 在 (2) 出现。按 $\alpha_i$ 可在每份分别换成 $F_W$ 的可行约束，亏量只会减小。不能把两场的 $S$ 自行当作相同。当 $F_Z(f)=1$ 时 $S_Z$ 退化，可先共同退步；若退步损失与 $S$ 同阶，(2) 未承诺趋零。对比 09 整网 (4)，该稿只看跨面亲和费用；在两种估计均可用时可以对总损失直接取较小者。
