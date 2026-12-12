# 首根局部接触的一枚径向数值

采用 [t13w 首根接触 (1)–(3)][order] 的前提，另用[短点平方][square]、[两窗展开][remote]、[远端严格 Rayleigh][far]、[两盒投影][pair]、[严格首根曲率][strict]及[严格双插入][positive]。这是条件推导。和 [t13s 共用单窗律][touch] 相比，下面只附加一个标量相同，结论也弱一些。

## 条件和结论

取两枚实际切线 $X,Y$，允许各乘正常数。$v$ 是处处严格正的 Schwartz 窗。对 $Z=X,Y$ 记
$$
 M_Z(w)=E e^{\mathrm i Z(w)},\quad H_Z(w)=\mathcal L_Z(\sin Z(w)),\qquad
 d_Z=-D M_Z(v)[v],\quad F_Z=\text{首正根倒数}.
$$
$\mathcal L_Z$ 以 $\mathcal L_Z(Z(h))=\int h$ 定标。设
$$
  F_X(v)=F_Y(v)=1,\qquad F_X(v+t h)\le F_Y(v+t h)                   \tag{1}
$$
对每枚实光滑紧支 $h$ 和充分小的 $|t|$ 成立，邻域可依赖 $h$。再设
$$
   \frac{D^2 M_X(v)[v,v]}{d_X}
     =\frac{D^2 M_Y(v)[v,v]}{d_Y}.                                  \tag{2}
$$
则有以下结论。

* $D^j M_X(v)/d_X=D^j M_Y(v)/d_Y$，$1\le j\le3$。
* 两场零源二点相同，且 $D^j H_X(v)/d_X=D^j H_Y(v)/d_Y$，$0\le j\le2$。
* 对所有光滑紧支实窗 $g$，
  $$
       \mathcal L_X(X(g)^3)=\mathcal L_Y(Y(g)^3).                  \tag{3}
  $$
  因此 $H/M$ 在零源的三次项也相同。

## 三阶接触

记 $W=M_X/d_X-M_Y/d_Y$，$T_j=D^j W(v)$。按[首根接触][order]，有共同正法向
$$
       n=-DM_Z(v)/d_Z,\qquad n(v)=1,\qquad T_2(f,g)\le0
           \quad(f,g\ge0).
$$
(2) 使 $T_2=0$。实际上任两枚非负紧支窗均受 $v$ 的正常数倍支配，代入正双线性型 $-T_2$ 即得，再由线性及连续性推广。已有 $W(v)=T_1=0$。

沿 $w(t)=(v+t h)/F_Y(v+t h)$，由 (1) 有 $W(w(t))\ge0$。故 $T_3$ 在 $\ker n$ 上为零。这里先在 $h-n(h)v$ 上展开，再由连续性延至整个 Schwartz 切平面。因此存在连续对称双线性型 $Q$，使
$$
         T_3(h,h,h)=n(h)Q(h,h).
$$
对 $n(k)=0$，有 $3 T_3(h,h,k)=2 n(h) Q(h,k)$。取 $h=\phi_{x,a}$ 是非负光滑单位质量磨光点。乘任意光滑紧支函数 $b(x)$ 积分，左边在 $a\downarrow0$ 时趋零，因为每边零场方差项均乘 $DM_Z(v)[k]=0$，其余由[短点平方 (1)][square]消去。右边趋于 $2\int b(x)n(x)Q(x,k)\,dx$。确实两个密度都局部有界，按[共用单窗律末节][touch]，$Q(\cdot,k)$ 是 $T_3$ 固定两槽与 $n$ 的线性组合，可用 Wick 和二点行和，再用 Lebesgue 微分。故 $Q(\cdot,k)=0$，于是 $T_3=c n^{\otimes3}$。

任取光滑紧支实 $g$，$g_L=\tau_{L e_1}g$。因 $n(g_L)\to0$，有
$$
  0=\lim_{L\to\infty} T_3(v,g_L,g_L)=E X(g)^2-E Y(g)^2.
$$
最后一步由[两窗展开 (1)][remote]求导，单窗一次导数除以 $d_Z$ 为 $-1$，远窗二次导数为负方差。由极化得二点相同。再对 $T_3(\phi_{x,a},\phi_{x,a},v)$ 取迹，此时两方的零场方差相同，故在差中抵消。左侧趋零，右侧给 $c\int b n^2$，故 $c=0$。

共用轴向二点 $K=K(L)$ 趋零。将 $T_{j+1}$ 的一槽放远，用积分一的 $g_L$，其余 $j$ 槽固定，同除以 $K$ 后由[两窗展开 (1)][remote]得 $D^jH_X(v)/d_X=D^jH_Y(v)/d_Y$，$0\le j\le2$。这也给 $n(g_L)=O(K)$ 对任意固定 $g$ 成立。

## 磁荷导数不平行于法向

记 $B=D^2M_Z(v)/d_Z$，$p=H_Z(v)/d_Z>0$，$q=DH_Z(v)/d_Z$。主张有实紧支光滑 $z$，满足
$$
                         n(z)=0,\qquad q(z)\ne0.                  \tag{4}
$$
对积分一的非负 $g$，有 $q(g_L)=o(K)$。这里使用[两盒投影 (2) 后的奇偶项][pair]。读数为 $\cos Z(v)$ 和 $Z(g_L)$，两者均值零，前者偶后者奇，因此磁荷只余 $O(P)$，而 $P\lesssim K L^{-\eta}$，见[多盒稿 (1)–(3)][addition]。为容许 Schwartz 尾，将 $v$ 截在半径 $l=L^\delta$ 内，$\delta>0$ 足够小。两盒尺度比成为 $L/l$，$d^2\lesssim K l^{2\beta}$，$\beta<3/4$。换回 $\mathcal L_Z$ 至多再付 $C l^\beta$。取 $3\beta\delta<\eta(1-\delta)$ 即可。截断后余下的均值项快于任意逆幂，尾部本身逐个二幂壳用 $\mathcal L_Z$ 的盒上一次矩界，至多损失 $C(L+l')^\beta$，$l'$ 为该壳半径，故仍快于任意逆幂。再用 $n(g_L)\sim p K$，若 $q$ 平行于 $n$ 则 $q=0$。

但对任一非负非零光滑紧支 $f$，[严格曲率 (1)][strict]用于 $f/n(f)-g_L/n(g_L)$，由[严格双插入 (4)][positive] 得
$$
   \frac{2B(f,g_L)}{n(f)n(g_L)}
      \ge \frac{B(f,f)}{n(f)^2}
             +\frac{B(g_L,g_L)}{n(g_L)^2}
      \ge \frac{B(f,f)}{n(f)^2}>0 .
$$
左边趋于 $-2q(f)/(p n(f))$，故 $q\ne0$，证明 (4)。

## 四次项的奇偶分离

因 $T_3=0$，再展开 $W(w(t))$ 得 $T_4(h^4)\ge0$ 对 $n(h)=0$ 成立。取 $z$ 如 (4)，$g$ 任意光滑紧支实窗，令 $u=g_L-n(g_L)v$，记 $\Delta$ 为 $X$ 值减 $Y$ 值。则
$$
 \begin{aligned}
 T_4(u^4)&=O(K^2),\qquad T_4(u^2,z^2)=O(K),\qquad T_4(u,z^3)=O(K),\\
 T_4(u^3,z)&=-K q(z)\,\Delta D^3 H_Z(0)[g^3]+o(K).
 \end{aligned}                                                     \tag{5}
$$
说明第一项需要强于通常两窗展开的偶混合。四槽都放远时，局部因子 $\cos Z(v)$ 均值为零，远端为 $Z(g_L)^4$，两者均偶。按[多盒稿的偶投影界][addition]，投到两盒各自分隔面后的中心化项均为 $O(P)$ 乘一次绝对矩。故配对为 $O(P^2)=O(K^2)$。Schwartz 截断同 (4)，无需磁荷换单位。其余项用[两窗展开][remote]即可。三槽放远时乘积项为零，磁项给第二行的主式，或在本地槽为 $v$ 时给 $O(K)$。两槽放远时差的乘积项由 $T_2=0$ 及二点相同消去，故只余 $O(K)$。一槽放远时同样 $O(K)$。逐槽代回 $u$ 与 $g_L$ 的差即得 (5)。

最后把 $u\pm\sqrt K\,z$ 代入四次型，除以 $K^{3/2}$。除去两侧符号相反的 $4 T_4(u^3,z)/K$ 外，其余均趋零。由非负性、(4) 得 $\Delta D^3 H_Z(0)[g^3]=0$，即 (3)。

(1) 的局部序与 (2) 的标量取等仍为附加条件。没有由此得到全部高阶磁荷相同，亦未给出 C 的证明。

[order]: ../../20261211-scale-rigidity/zero/contact.md
[touch]: ../../20261211-tangent-uniqueness/field/contact.md
[square]: ../../20261211-tangent-uniqueness/field/square.md
[remote]: ../../20261211-ising-kac-fold/extremal/remote.md
[far]: ../../20261211-scale-rigidity/zero/remote.md
[pair]: ../../20261211-scale-rigidity/response/cubic.md
[addition]: ../../20261211-scale-rigidity/response/addition.md
[strict]: ../coefficient/tangent.md
[positive]: ../../20261211-scale-rigidity/zero/strict.md
