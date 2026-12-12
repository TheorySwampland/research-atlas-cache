# 一团有可见分裂而对面远窄于观察长度

ising-max-03，Lacia。沿用[短长度迹 (2)–(8)](contact.md)和 [同号样本稿](frequent.md)中的逐切线模型。以 t16w [两团移槽 (1)][capture]、[普通输出 (3)–(5)][cluster]、[两宽度 (3)–(4)][unequal]、[临界图 (5)][compact]（Git blob `b73a4938af31`、`12a5d90243ee`、`02eb0e39a6f9`、`42187f65d0a9`）及各自候选输入为前提。下文直接用 02 的无自旋上限估计给出的短长度输出。无须先选一个恒离一的系数。

## 断言

若实际切线 $X$ 的线段内段 $D_X$ 不恒为零，固定 [06 环带稿][pair]的任意合法开段 $L,U,I_0$，$I_0$ 取正侧。$m(h)^2=h K_X(h)$，$\beta<3/4$ 是滑动上幂，取
$$
      0<\gamma<(3-4\beta)/5,\qquad
       l_h=\frac{h^{1+\gamma}}{m(h)} .
$$
以 $\tau$ 表 $Z$ 在正长度上对内部位置概率 $\mu$ 的平方谱测度。存在正数 $a,A,c,C$ 和两两不交的有界开区间 $J_-<0<J_+\Subset I_0$，使对每个充分小的 $h$，
$$
  \boxed{\qquad
      \tau(\mathcal P_h)\ge
                  \frac{c}{m(h)^2 m(l_h)^2} .
                     \qquad}                                       \tag{1}
$$
事件 $\mathcal P_h$ 要求 $\Lambda\in L$ 及以下两项**同时**成立。

* 存在写法 $\mu=\mu_-+\mu_+$，两份为正测度，右份总质量 $t\in U$。两份的质心 $u_\pm$ 分别在 $J_\pm$。有
$$
    \int(x-u_-)^2\,d\mu_-\le C l_h^2,\qquad
    \int(x-u_+)^2\,d\mu_+\le C h^2 .
$$
* 对右份有
$$
   (\mu_+\otimes\mu_+)
     \{x,z\in I_0:\ ah\le |x-z|\le Ah\}\ \ge c .                    \tag{2}
$$
可要求 $\mu_+$ 支在 $I_0$。在第一项取固定小盒内的光滑分配即可，以下证明也可据此取可测子事件。一般存在量词只需在完备化的测度上读取，或用闭内盒与闭距离条件使之为闭投影。

因而右份方差至少 $c' h^2$，不只是上界。用[同号样本稿](frequent.md)的 $d(\mu)=\inf_{t\in U}W_2(\rho,\rho_t)$，有
$$
                c' h\le d(\mu)\le C' h
                         \quad(\mu\in\mathcal P_h).                 \tag{3}
$$
上界用两份质心作中介。总质心为零，组间方差与 $\Lambda^2$ 相差 $O(h^2)$，将两质心按同一倍率放大到单位化的两点所需位移为 $O(h^2)$。下界用 (2)，见[同号样本稿 (3) 后](frequent.md)，在 $q=1/h$ 时 $k(q(x-z))$ 于所示距离带有正下界。可另对反射的一侧得相同结论，未要求反射后的事件与本事件相交。

若只要求左份方差 $\le C h^2$，保持 (2) 和 (3)，则 (1) 右边可以加强成 $c m(h)^{-4}$。这给[同号样本 (2)](frequent.md)的一份定宽结论，去掉指数权并使单份概率上的同号距离事件有固定正质量。其代价是使用较新的无自旋短长度输入。

## 从输出构造矩窗

取短长度迹稿 (5)–(6) 的 $\psi,T,\Pi,v$，以及插入横窗 $I$、输出横窗 $J$ 和两份正紧纵带。用 $p,p'$ 表加回质心 $Y,Y'$ 后的实际位置概率，$w=b'/b$。几何小盒按两团稿选择，使
$$
       (Y'-y)\sqrt{w(1-w)}\in L,\quad w\in U,\quad
                         (1-w)(Y'-y)\in I_0
$$
在所用紧支盒上均有正余量，$y\in I,\ Y'\in J$。这由内段的实解析及非恒零性取得。源的 $Y$ 窗也取足够小。选 $\theta$ 如两团稿，在 $J$ 的固定邻域为一、在 $I$ 的邻域为零，且 $\operatorname{supp}\theta-Y\Subset I_0$。写
$$
   W=p(\theta),\quad u=\frac{p((1-\theta)x)}{1-W},\quad
   v_R=\frac{p(\theta x)}W,\qquad
   V_-=p((1-\theta)(x-u)^2),\quad
   V_+=p(\theta(x-v_R)^2).
$$
取实光滑紧截断 $\chi$，在目标几何及一固定邻域为一，在其支撑上 $W\in U,\ \Lambda\in L$，$u-Y,v_R-Y$ 在所述两开段内。分配 $1-\theta,\theta$ 后再减 $Y$ 就给出所需两份。$\chi$ 只用 $W,p(x\theta),p(x),p(x^2)$ 等有限个矩。

输出投到短长度迹稿 (6) 的加强事件，取 $d$ 小于 $J$ 至 $\theta\ne1$ 的间距，尾界 $R_d(\mu')\le C_d l_h^2$。记此投影连同 $\Pi$ 为 $E_h$。由该稿
$$
                     \|E_h T\psi\|\ge c_1/m(h).                     \tag{4}
$$
假如一致守恒读数给出
$$
                        p=(1-w)\delta_y+w p'                       \tag{5}
$$
对所测各矩成立，则 $\chi=1$，$V_+\le h^2,\ V_-\le C_2 l_h^2$。分别以 $Y'$ 和 $y$ 作为候选质心即可，后式用 $1-\theta$ 非零处
$|x-y|\le C|x-Y'|$。两条件仍有固定倍放宽的余量。

取短长度迹稿 (3) 的距离窗 $f$。加测
$$
                  H=p\otimes p\big(\theta(x)\theta(z)
                                     f((x-z)/h)\big).
$$
由 (5) 中插入位置的 $\theta(y)=0$，$H$ 至少为 $w^2(c_0-O(h^2))$，其中 $c_0$ 为输出 (6) 的严格门槛。确实 $p'(1-\theta)\le C h^2$，两次取样至多丢掉两倍这个数。可用有限矩实现。将 $\operatorname{supp}\theta$ 上每份 $\theta$ 乘以网距 $\epsilon h$ 的非负光滑单位分解，按格心在 $f$ 中求值并求和，得到 $\widetilde H$。取固定 $\epsilon$ 小到误差低于下界的十分之一。每个点的分解重叠有界，一阶导数和为 $O(1/h)$。故 $\widetilde H$ 关于搬运概率的梯度模至多 $C/h$，常数不读表长。以下所用 $\widetilde H$ 的正门槛在支撑和平台上都留余量，并使截断函数及其梯度支撑上有 (2)，只需将门槛常数调小。

## 一次移回

令 $P_h$ 为 $\chi$ 乘 $V_-/l_h^2,\ V_+/h^2$ 的光滑上截断和 $\widetilde H$ 的光滑下截断。取值 $[0,1]$，使上述输出的所有相容输入上为一且留余量。则
$$
                          E_h T\psi=E_h T P_h\psi .                 \tag{6}
$$
补充有限读数用法。逐插入位置 $y$，每一枚固定窗 $g$ 的 $b(p(g)-g(y))$ 有光滑演算的移槽式。取 $1,x,x^2,\theta,x\theta,x^2\theta$ 及上述各小格窗，非紧的多项式按两团稿最后一节用截断极限。若给出 $b,b'$ 及全部守恒读数，输入相应矩必等于 (5) 的相应矩。故 (5) 只用有限矩，完全不把这份等式作为两个真实位置随机变量之间的逐点转移核。对固定 $h$，输出紧读数集与输入 $(1-P_h)\psi$ 的可能守恒读数隔开。可用守恒读数的光滑分隔窗，先在 $D=(1+2ab)^{1/2}$ 图两端移槽，再按[右团稿 (4) 后][cluster]按 $y$ 分有限小段取同一分隔式并延至普通输出投影。实际使用输出投影时只要求其谱支撑满足上述有限个闭不等式，不需要它保持质量图。因而加入的格数不在估计中累计误差。

两宽度稿给 $\mathcal G(V_\pm)\le C V_\pm$，其中 $\mathcal G$ 是位置搬运的一次梯度模平方。因此
$$
             |P_h|^2+l_h^2\mathcal G(P_h)
                            \le C\mathbf1_{\mathcal P_h}
$$
在 $\psi$ 所用外变量盒内。先前 $\widetilde H$ 的 $O(1/h)$ 在这里足够。按两团稿的调和输入型公式（在所取 $L$ 上 $S_e=-2Z,\ M^2 S_e=0$），以及临界图 (5)，逐次有
$$
  \|P_h\psi\|+l_h\|D P_h\psi\|
                     \le C \sqrt{\tau(\mathcal P_h)},\qquad
          \|T P_h\psi\|\le C m(l_h)\sqrt{\tau(\mathcal P_h)} .
$$
将 (4)、(6) 合用即得 (1)。取 $l_h=h$ 重做，尾矩只用 $\Lambda'\le h$，得所说的等宽版本。整个推导没有使用精确两位置谱事件上的质量图正则性。

[capture]: ../../20261211-conformal-locality/marginal/capture.md
[cluster]: ../../20261211-conformal-locality/marginal/cluster.md
[unequal]: ../../20261211-conformal-locality/marginal/unequal.md
[compact]: ../../20261211-conformal-locality/marginal/compact.md
[pair]: ../../20261211-c4-06-exterior-response/invariant/annulus.md
