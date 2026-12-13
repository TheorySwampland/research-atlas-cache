# 两片同时回填时的相对配分、孤立方向根与共同切线

Lacia，ising-max-09。候选。接[分开的两片 (1)](fork.md)（7b8b0f68）、[穿根系数 (1)–(3)](continuity.md)（688a480d）、[两枚内标 (2)](inside.md)（fa576d9b）、[有源补偿 (5)](recharge.md)、[相对配分的谱移 (3)](interlace.md)（1d694a9b）及 04 [正底表的二元表示](../../20261211-scale-information/contact/pencil.md#固定虚角上的二元表示)（227ae59a）。用有界的片间协方差，不要求每片的自协方差有上盖。本页允许两片各自有任意多实际位置。

## 先从真实整表删两片

按分片稿取原格真极大点 $f_U=h_U+k_U$，$F_U(f_U)=1$，内份 $h_U$、外份 $k_U$，以及两片正方向 $a_{1,U},a_{2,U}$。记 $a_U=a_{1,U}+a_{2,U}$。固定充分小 $\epsilon>0$，
$$
       b_{j,U}=\epsilon a_{j,U},\qquad b_U=\epsilon a_U,\qquad
       v_U=f_U-b_U,\qquad h_U^-=h_U-b_U .
$$
省略 $U$。在两片回填坐标上取
$$
     D(x,y)=
     \frac{M(v+x b_1+y b_2)M(v)}
              {M(v+x b_1)M(v+y b_2)} .
$$
存在 $c>0$ 与 $C<\infty$，不读行号及充分小的 $\epsilon$，有
$$
  \boxed{\begin{aligned}
   &R_v(b_j)\ge1+c,\qquad R_v(b)=1,\qquad
                           \Gamma_{b_1 b_2}(v)\asymp1,\\
   &|D(x,y)|\le C\qquad (|x|,|y|\le1+c/2),\\
   &D(1,1)=0,\qquad -D_x(1,1),-D_y(1,1)\asymp1,\\
   &\lambda_2^v(b)\le1-c'\qquad(c'>0).
  \end{aligned}}                                                   \tag{1}
$$
$\lambda_2^v(b)$ 为 $M(v+s b)$ 的第二枚正倒根，缺项时置零。小 $\epsilon$ 时还有更精确的极限，见下文 (4)。这一根隙是在**删过两片后的回填方向**上取得，未给原表径向第二根的间隔。

## 各自根前

记 $u=h^-+x b_1+y b_2$，
$$
             S(x,y)=\frac{M(u+k)}{M(u)M(k)} .
$$
在 $0\le x,y\le1$ 的实方块上，内荷在固定范围内，$D_{a_j}J(u)\asymp1$。确实按有源方向的逐点势上盖，$h_i(u)/h_i(h)$ 在 $1+O(\epsilon)$ 内。由分片稿的分离、两枚内标 (2) 和[无宿主两点 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268），
$$
    |S_x|+|S_y|\lesssim\epsilon,\qquad |S_{xy}|\lesssim\epsilon^2.
$$
这里两标可分别在两个方向上积分，因为间距有固定下盖。单向上盖在一边略超出一时仍成立，内份可加且内荷及贴壁费用仍有上盖。后者用[新方向 (4) 前](probe.md)的证明，只用实际内荷的上盖。

$S(1,1)=0$，由单向上盖方块内 $0\le S\lesssim\epsilon$。按[小分母比较](narrow.md#一张面使配分比很小)有 $-S_x,-S_y\asymp\epsilon$。于是
$$
        S(0,0),\ S(1,0),\ S(0,1)\asymp\epsilon .
$$
沿坐标轴继续至 $1+c$，单向上盖保证 $S$ 仍为正，内份也严格根前。故两根长度有 (1) 的下盖。实原点处
$$
 \Gamma_{b_1 b_2}(v)
      =\Gamma_{b_1 b_2}(h^-)
                  +\frac{S_x S_y}{S^2}-\frac{S_{xy}}S .
$$
首项 $O(\epsilon^2)$，中项 $\asymp1$，末项 $O(\epsilon)$，得片间协方差。

## 去掉片内大谱

由于两张单片表各自的负倒根模也不大于首正倒根，$D$ 在所列复闭双盘的邻域全纯。在有限二元表示中，两块为 $D_1,D_2$，交叉块 $Q$。有
$$
    D(x,y)=\det\!\left[
      I-xy(I-x D_1)^{-1}Q(I-yD_2)^{-1}Q^*\right],
             \qquad \|Q\|_{\rm HS}^2=\Gamma_{b_1 b_2}(v).          \tag{2}
$$
这里的等式在有限逼近上按各自的值读。两侧预解式有一致算子范数上盖，而中间两份 $Q$ 给迹范数上盖。故行列式有一致模上盖，按相对配分的谱移稿 (3) 中同一逐行传递得到 (1) 次行。

以 $h^-$ 代替 $v$ 的相对配分记为 $D_{\rm in}$。同一公式及内表两方向的固定余量给 $D_{\rm in}=1+O(\epsilon^2)$ 于该双盘。实方块内
$$
           D(x,y)=D_{\rm in}(x,y)
                   \frac{S(x,y)S(0,0)}{S(x,0)S(0,y)} .
                                                                    \tag{3}
$$
故 $(1,1)$ 处两偏导为负，各有固定上下盖。由复上盖，二阶导数在该点的固定邻域有界，沿对角线得固定简单零点邻域。两分母无根，故 (1) 的末行成立。

## 两场共同的一阶项

令
$$
        \omega_j=\frac{D_{a_j}F(f)}{D_aF(f)},\qquad
          \omega_1+\omega_2=1,\qquad \omega_j\asymp1.
$$
$\omega_j$ 在两场逐行精确相同，因两片都是相同整格变动。由 (3) 在 $(1,1)$ 读到 $D_x/D_y=\omega_1/\omega_2$。还可取共同子列，在固定小复盘中同时解 $D_U(x,y_U(x))=0$，有
$$
          y_Z(1)=y_W(1)=1,\qquad
          y_Z'(1)=y_W'(1)=-\omega_1/\omega_2,\qquad
          y_Z(x)\ge y_W(x)
$$
于实邻域，方向按 $x$ 增加、$y$ 调整的约定。确实偏导有下盖和邻域控制；在实根上首根条件沿解延续，亦可从单片轴 $F<1$ 和近旁唯一零点证明。严格地，从 $D(1,y)$ 在 $0\le y\le1-\eta$ 的固定正下盖（由 (3)）及复上盖，在 $x$ 充分靠近一时该段仍无根，再用邻域中的唯一根。大侧根处两份整格试验均非负，用真格首根序即得实不等式。

若同时令 $\epsilon\to0$，由穿根系数 (2) 于沿方块的 $O(\epsilon)$ 内荷变动，$S(x,y)/S(0,0)=1-\omega_1x-\omega_2 y+o(1)$ 一致成立。因两个方向上内表一阶导数变化为 $1+O(\epsilon)$，穿根系数的相对变化一致小，沿直线积分即可。结合 (3) 及正规族唯一性，在稍小的共同双盘中
$$
     \boxed{\quad
          D_U(x,y)=
          \frac{1-\omega_1 x-\omega_2 y}
                        {(1-\omega_1x)(1-\omega_2y)}+o(1) .
          \quad}                                                   \tag{4}
$$
可先缩小 $c$ 使右边两分母不消失。这里 $\omega_j$ 可以随行变。可用 (4) 直接看到，只有无穷小回填量时的一阶物理根及其整格法向，仍允许所有其它有限剂量响应不同。
