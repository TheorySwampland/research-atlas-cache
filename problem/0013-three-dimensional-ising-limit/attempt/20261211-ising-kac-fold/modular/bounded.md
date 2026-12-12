# 一个有界区域足以补光向平移

取[光向平移稿](null.md)的记号。固定一对平行楔 $W_0,W_1$。以下不指定任何磁窗、短距单位、对易子局部化或横向平移的交织。

**定理。** 对题面方差归一的两条实际磁切线，整场同律等价于存在一个保真空酉，同时将 $X$ 侧的三个代数映到 $Y$ 侧对应的三个代数

$$
            \mathcal W(W_0),\qquad \mathcal W(W_1),\qquad
                   \mathcal M(D_1((10,0))).
 \tag{1}
$$

第三枚是零时面以 $(x,y)=(10,0)$ 为心的单位圆盘，亦即相应的因果菱形代数。若将圆盘换成平面菱形 $\{|x-10|+|y|<1\}$，且另有一列 $g_X(h)\le C g_Y(h)$，第三枚只要求单向包含。这个版本的证明更短，见末节。还未证明不同切线之间确有 (1) 的酉。

## 固定两点

令 $A=10,\ b=1/2,\ L=\sqrt{1-b^2}$，取
$$
         p_\pm=(0,A,\pm b)
$$
为 Minkowski 坐标中的零时点。按[光向平移稿](null.md)，$V$ 交织
$$
   L_{a,s}(u,v,y)=(a+e^s u,e^{-s}v,y).
$$
令 $Q$ 为 (1) 中单位圆盘对应的因果菱形。对 $\epsilon=\pm1$，取 $L_{a_\epsilon,s_\epsilon}$ 使其将
$(0,A+\epsilon L,\pm b)$ 同时送到 $p_\pm$。显式地
$$
 s_\epsilon=\log((A+\epsilon L)/A),\qquad
 a_\epsilon=A-e^{s_\epsilon}(A+\epsilon L).
$$

令 $Q_\epsilon=L_{a_\epsilon,s_\epsilon}Q$。原盘的两尖点变成
$$
 (t_{\epsilon,\pm},x_{\epsilon,\pm},0)=
          (-\epsilon L\sinh s_\epsilon\pm\cosh s_\epsilon,\,
           A-\epsilon L\cosh s_\epsilon\pm\sinh s_\epsilon,0).
$$
时间分量一正一负。写 $z=x-A$，取两尖点的光锥与零时平面相交，其圆周方程为
$$
 \rho_{\epsilon,\pm}(x,y)=z^2+y^2-b^2+
               2(\epsilon L\cosh s_\epsilon\mp\sinh s_\epsilon)z=0.
 \tag{2}
$$
$\{\max_\pm\rho_{\epsilon,\pm}<0\}$ 是菱形的零时内截面。$\{\min_\pm\rho_{\epsilon,\pm}>0\}$ 位于菱形的因果补内。后一项因为菱形中每个正时间点都在上尖点的过去，每个负时间点都在下尖点的未来。

## 由微移得到两枚小盘

取 $B_h\in\mathcal M_X(D_h(p_i))$，$i=+$ 或 $-$。同时微调光平移和推进，令
$$
 L_{\epsilon,\delta}=L_{a(\delta),s(\delta)},\qquad
 s(\delta)=\log((A+\epsilon L+\delta)/A),\qquad
 a(\delta)=A-e^{s(\delta)}(A+\epsilon L+\delta).
$$
则 $L_{\epsilon,\delta}^{-1}p_i=(0,A+\epsilon L+\delta,\pm b)$。取 $\delta=-\epsilon K h$ 时它在原盘内，$\delta=+\epsilon K h$ 时它在原盘外，径向余量都至少 $LK h/2$。逆变换对小菱形的扩张为固定倍，故第一枚像菱形包含小菱形，第二枚与它严格类空。以下一律用这个同时微调两参数的选择。

由 (1)，$\widetilde B_h=V B_h V^*$ 属于第一枚 $Y$ 菱形代数，并与第二枚 $Y$ 菱形代数对易。这给出它与零时面上任意足够小片的乘法和局部重采样对易，只要小片的指定支撑严格位于以下任一处。

* 第一枚菱形的因果补内部。
* 第二枚菱形的内部。

这里只需覆盖中每一点的一个小邻域。先取一个固定大方框盖住上述所有尖点的光锥和零时面交圆，框外已可用第一项。在框中两个微调分别使 (2) 改变 $O(h)$。故未覆盖点对两种 $\epsilon$ 都满足

$$
 |z^2+y^2-b^2+2\epsilon L\cosh(s_\epsilon)z|
             \le 2|\sinh s_\epsilon|\,|z|+C h .
$$

两式相减，用 $L\cosh s_\epsilon>|\sinh s_\epsilon|$ 得 $|z|\le C'h$，代回得 $|y^2-b^2|\le C''h$。所以整个未覆盖集合都落在 $p_\pm$ 的两枚 $O(h)$ 小盘内。


## 两枚小盘的纤维

扩大固定倍数，以上对易性给出

$$
          \widetilde B_h\in\mathcal M_Y(D_{Ch}(p_+))
                         \vee\mathcal M_Y(D_{Ch}(p_-)).
 \tag{3}
$$

说明这里并未假设一般不连通开集的对偶性。记两个小盘的记录为 $u_+,u_-$，分别留固定倍宽的缓冲 $e_+,e_-$，其余为 $c$。小盘先取到足以覆盖所有未覆盖点并留正距，缓冲的外径小于最后的 $Ch$。用[楔交稿 (5)](wedge.md)的纤维论证，将 $u=(u_+,u_-)$、$e=(e_+,e_-)$ 分组。$\widetilde B_h$ 与 $u$ 外全部乘法对易，且 $c$ 的每个内点都有可用的局部重采样。矩阵元逐块删除时，在任一固定外框、离 $c$ 边缘固定正距的紧集内，开覆盖的 Lebesgue 数为正，可以取足够小的统一网格。最后的圆周邻带变成两条，条件信息结论不变。故在 $u$ 的条件参考律表示下，$\widetilde B_h$ 只是一族依 $e$ 而变的纤维算子。

又可把参考律换为 $\nu_+(du_+\mid e_+)\nu_-(du_-\mid e_-)$，其中各自只条件本盘缓冲。它与给定 $e$ 的两盘参考律有双向有界密度，由分离比较。换算仅在 $(u,e)$ 纤维内进行。按[乘积稿 (3)](split.md)及其投影计算，在新参考律下两个小盘各自的乘法、缓冲系数和完整更新投影生成各自的全纤维算子。两组缓冲的底测度等价于边际乘积，故它们共同生成全部依 $e$ 的纤维算子。这证明 (3)。

[两楔稿 (2)](selection.md)的一枚有界替身此时换成一个同时读两个半径 $O(h)$ 小球的 $W$，仍有

$$
      \|W\|_\infty\le C\|\widetilde B_h\|,\qquad
      \langle\Omega,\widetilde B_h T_1^Y G\rangle=E[W G(Y_1)] .
 \tag{4}
$$

只需同时取两枚固定倍球壳，把两上半壳合为 $y$、两下半壳合为 $y'$。给定两壳后，两内区与外区条件独立，由各壳分隔逐次应用。给定平面后上下独立同律，所有密度界分别给每一端支付固定常数。仍用 (4) 的单边证明，可让 $W$ 同时读 $e,y,y'$。

## 两个小球的磁主项相加

记这两个小球记录为 $a_+,a_-$，边际为 $\mu_+,\mu_-$，小球取开内部，面迹从内部恢复。令 $Z=Y_1$，边际 $\mu_Z$。设 $d_h=1/g_Y(h)$。在三份边际的乘积下有

$$
 \frac{dP(a_+,a_-,Z)}{d(\mu_+\mu_-\mu_Z)}
      =1+k_+(a_+,Z)+k_-(a_-,Z)+O(d_h^2)
 \tag{5}
$$

且各 $k_i$ 为二元联合密度减一，余项按本质上确界估计。确实，先在原格给定时间一整面的自旋。每一小球的条件密度对其边际是 $1+O(d_h)$，由[内外比较][mix]。两小球给定整面后的联合律对条件边际乘积是 $1+O(d_h^2)$，由[共同实场的交叉比][odds]及[两盒接线比较][mix]，恢复被删整面只增大零场接线二点。乘起后即为 (5)。写开 (5) 后所有项都是联合边际或独立边际的乘积，余项是正负两个密度不等式，故原格不等式直接以有限柱测试传极限，无需把条件于整面的密度另取极限。

特别地，对任意 $W=W(a_+,a_-)$，令 $W_i(a_i)$ 是按另一份独立边际对 $W$ 积分所得。由 (5) 对 $G$ 中心化得

$$
 \left|\operatorname{Cov}(W,G(Z))
              -\sum_{i=\pm}\operatorname{Cov}(W_i,G(Z))\right|
                       \le C d_h^2\|W\|_\infty E|G|.
 \tag{6}
$$

现从任一趋零列取出 $g_X(h)\le g_Y(h)$ 的子列，若没有则交换两律并用 $V^*$。取 $B_{h,i}^X$ 为[光向稿 (3)](null.md)在 $p_i$ 的同一类截断小磁窗。把 (4)–(6) 用于其像，再在两个小端分别使用[两楔稿 (4)](selection.md)的磁主项，得

$$
 \left\|e^{-D_Y}\left(
       VB_{h,i}^X\Omega-\sum_{j=\pm} c_{ij,h}Y_0(\varphi_{h,p_j})
                 \right)\right\|
         \le C(h^\eta+d_h)\log(1/h)\longrightarrow0 .
 \tag{7}
$$

这里 $W$ 中心化，$\|W\|_\infty\le Cg_X(h)\log(1/h)$，使二球余项在 (7) 中至多 $C d_h\log(1/h)$。若 $W_i$ 有常数项，先减去再应用秩一式。

## 混合矩阵只能交换两条线

沿 (1) 的群作用把 (7) 两端按[光向稿 (3)–(6)](null.md)涂抹。记 $\Xi_{X,i}(F)$ 为在 $p_i$ 的类时轨道所获的单场向量。得到一个常矩阵 $C=(c_{ij})$ 使

$$
                   V\Xi_{X,i}(F)=\sum_j c_{ij}\Xi_{Y,j}(F).
 \tag{8}
$$

说明系数极限。右边两个向量分布线性无关。用两个位于各自轨道的测试，取类空间距相同的两个参数点，所得配对矩阵的对角为 $K_Y(l)=g_Y(l)^2$，副对角为 $K_Y(\sqrt{l^2+4b^2})$，严格正定，因为 $K_Y$ 严格递减。可用相同的两个小实参数窗 $F,F'$ 收缩，再把测试向量用能量有界谱支撑向量逼近，矩阵仍可逆。因此[光向稿 (5)](null.md)的两个配对就迫使每行 $c_{ij,h}$ 收敛。再取任意测试和任意能量有界谱支撑向量得 (8)。$C$ 实，因为与刚才两枚严格类空的 $Y$ 侧实测试配对，左边有界逼近和两测试都在相互类空的支撑组，依 (3) 有实内积。右边配对矩阵可逆且实。

令 $P$ 为两个坐标的交换矩阵，$l'=\sqrt{l^2+4b^2}$。对所有 $l>0$，(8) 在两侧用相互类空的参数点取内积给

$$
           K_X(l)1+K_X(l')P
                 = C[K_Y(l)1+K_Y(l')P]C^{\mathsf T}.
 \tag{9}
$$

两边正定，故 $C$ 可逆。以 $K_Y(l)$ 除，再令 $l\to0$，两份 $K(l')$ 有界，$K_Y(l)\to\infty$，故 $CC^{\mathsf T}=\lambda^2 1$，$\lambda>0$。写 $C=\lambda O$。在 (9) 取迹得 $K_X(l)=\lambda^2K_Y(l)$，再代回有 $O P O^{\mathsf T}=P$。两个实一维特征空间各自保持，故 $O\in\{1,-1,P,-P\}$。

于是每个 $X$ 轨道的单场向量只对应一条 $Y$ 轨道的单场向量。对两两严格类空的任意小参数窗，不同窗的两轨道并仍然两两严格类空。由 (3) 及[光向稿末节](null.md)的多点真空向量归纳、管解析延拓和面重建，得到两律只差同一磁单位，题面归一化消去它。这证得 (1) 充分，必要性由同律直接成立。


## 平面菱形的单向版本

第三枚代数换为 $\mathcal M(P)$，其中 $P=\{|x-A|+|y|<1\}$，只要求 $V\mathcal M_X(P)V^*\subset\mathcal M_Y(P)$。不必给整个 $P$ 另猜一种 Lorentz 变换律。取四个斜向半面 $H_{\epsilon,\tau}=\{\epsilon(x-A)+\tau y<1\}$，$\epsilon,\tau\in\{1,-1\}$。因半面代数已识别成楔代数，必有

$$
       \mathcal M_Y(P)\subset
       \bigcap_{\epsilon,\tau}
       \mathcal W_Y\{\epsilon(x-A)+\tau y+\sqrt2|t|<1\}.
$$

这次选单点 $p=(0,A,0)$。对每个 $\epsilon$ 取上述 $L_{\epsilon,\delta}$，但换 $L=1$，$\delta=-\epsilon K h$。则 $L_{\epsilon,\delta}^{-1}p$ 在 $P$ 的一个尖角内深度 $\asymp K h$。取 $K$ 大，$p$ 的半径 $h$ 小菱形逆像紧含于 $P$ 内一枚零时小圆盘对应的菱形。因此 $V$ 将其代数送到上述四个楔的 $L_{\epsilon,\delta}$ 像的交，两个 $\epsilon$ 都成立。

对任意零时点 $(0,A+z,y)$，在逆坐标中 $x=A+\epsilon+\delta+\cosh(s(\delta))z$，$t=-\sinh(s(\delta))z$。若该点不在相应的 $\epsilon,\tau$ 楔像的因果补内，则必有
$$
         \epsilon\cosh(s(\delta)) z+\tau y
                         \le K h+\sqrt2|\sinh(s(\delta))z| .
$$
取 $\epsilon,\tau$ 分别为 $z,y$ 的符号。因 $A=10$，$\cosh(s(\delta))-\sqrt2|\sinh(s(\delta))|$ 有统一正下界。故这些楔的外影交只剩 $|z|+|y|\le C h$。与上面同一局部化引理就给出 $V\mathcal M_X(D_h(p))V^*\subset\mathcal M_Y(D_{C'h}(p))$。在 $g_X(h)\le C g_Y(h)$ 的子列上调用[光向稿](null.md)即可，那里将 $x=1$ 同时换成 $A$ 不改证明。单向版本只在这一步用到短距归一化的比较。

[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
