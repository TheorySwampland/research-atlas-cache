# 有背景的磁荷混差有严格乘积下界

任意有限支撑的非负场 $h$ 均在 $Q_R$ 内，$i,j\in Q_R$，允许重合。写 $L=L(h)$ 为原格远端磁荷，$b_i=\partial_i L$，$q_R=g_R^2$。采用[外壳导数 (1)–(6)](derivative.md)、ising-c4-05 的[重叠投影 (3)–(8)](../../../20261211-ising-c4-05/third.md)及其上游候选。结论中不假定已有尺度律，不要求 $g_R L$ 远离零。

## 微分不等式

存在模型常数 $c>0$ 使
$$
      \boxed{\qquad
           -\partial_i\partial_j L(h)
               \ge c q_R L(h)\,b_i(h)b_j(h).
             \qquad}                                                \tag{1}
$$
等价地，令
$$
                  F_R(s)=\int_0^s \exp(c q_R u^2/2)\,du .
$$
则 $F_R(L(h))$ 在非负锥上仍递增且各坐标的两次混合导数非正。这里 $R$ 取固定的共同支撑半宽。特别对 $k\ge0$ 亦支在此盒时有
$$
     b_i(h+k)\le b_i(h)
                \exp\!\left[-\tfrac12 c q_R
                   (L(h+k)^2-L(h)^2)\right].                       \tag{2}
$$
由 $F_R(L)$ 的一阶偏导随各坐标非增即得。允许其它站有正硬钉，由有限强度极限解释。

## 将无穷远腿放进分歧域

取[外壳稿](derivative.md)的 $x=KR e_1$ 和 $S=\partial Q_{3R}$，另取 $S'=\partial Q_{2KR}$，$y$ 在 $S'$ 的充分远处。重叠投影的中转盒为 $Q_R(x)$，完全无场。对 $h$ 下的两个独立副本 $\sigma,\tau$ 置
$$
    U_z=(\sigma_z-\tau_z)/2,\quad V_z=(\sigma_z+\tau_z)/2,\quad
    Q_z^*=\sigma_z\tau_z,\qquad
                   A=U_i U_y,\quad B=V_j .
$$
这里将远端 $y$ 放在 $A$ 中。因此当 $i,j$ 接近乃至重合时，$A$ 中的两个位置仍可用**不同的壳**作条件预测。

为明确调用范围，[重叠投影 (5)–(8)](../../../20261211-ising-c4-05/third.md)给出如下结论。对非负背景，若在该稿 (4) 中，$A-E_hA$ 和 $B-E_hB$ 各自可在与中转盒内重叠读数的配对里换成中心化变量 $A',B'$，它们只读中转盒外且
$$
     E_h|A'|\le C_* |\operatorname{Cov}_h(A,Q_x^*)|/q_R,\qquad
     E_h|B'|\le C_* |\operatorname{Cov}_h(B,Q_x^*)|/q_R,             \tag{3}
$$
则
$$
     -\kappa_{3,h}(i,y,j)\ge
         c_{C_*} q_R^{-2}\Gamma(i,x)\Gamma(y,x)m_x\Gamma(j,x).    \tag{4}
$$
该推论只用重叠表 $\mathcal Q$ 内的读数，因为 (4) 的分子是给定 $\mathcal Q$ 后的中心化条件均值。对全部重叠读数的配对相同就给出相同的条件均值。这里 $C_*$ 在该稿小比例 $\delta$ 选取之前固定。若某个右侧因子为零，普通 GHS 即足够。

具体地，由同稿 (6) 及 GHS，
$$
 \begin{aligned}
     -\operatorname{Cov}_h(A,Q_x^*)
         &\ge \tfrac12\Gamma(i,x)\Gamma(y,x)
                    \gtrsim b_i q_R G(0,y),\\
      \operatorname{Cov}_h(B,Q_x^*)
         &=m_x\Gamma(j,x)\gtrsim q_R^2 L b_j .
 \end{aligned}
$$
此处用[外壳稿 (1)、(2)](derivative.md)。对 $A$，将 $U_i$ 换成给出两份 $S$ 后的内预测，将 $U_y$ 换成给出两份 $S'$ 后的外预测。取二者之积再减均值得到 $A'$。给出两壳后，内外两端和中间区条件独立，故替换精确。第一个预测的上确界由同稿 (1) 至多 $C g_R b_i$。第二个由[有号磁首项](../../higher/signed.md)及[远端式 (2)](../../transport/charge.md)至多 $C G(0,y)/g_R$。相乘即得 (3) 第一项。对 $B$ 直接用[外壳稿 (6)](derivative.md)，给出 (3) 第二项。此步保留 $L$ 因子，因而对弱场仍然有效。

代入 (4)，得到
$$
       -\kappa_{3,h}(i,y,j)\gtrsim
          q_R^{-2}\cdot b_i q_R\cdot G(0,y)\cdot L q_R\cdot b_j q_R .
$$
除以 $G(0,y)$ 并送远得 (1)。重叠投影若要求 $R$ 充分大，小的 $R$ 可统一扩大到一个固定常数，不改变估计。

## 任意增量

取同盒中三份非负场 $h,P,Q$。令
$$
 \begin{aligned}
   a&=L(h),\quad p=L(h+P)-a,\quad q=L(h+Q)-a,\\
   D&=L(h+P)+L(h+Q)-L(h)-L(h+P+Q).
 \end{aligned}
$$
则
$$
          \boxed{\qquad D\ge c' q_R\, p q\,(a+p+q) .\qquad}        \tag{5}
$$
允许任意重叠、任意强度及硬钉。$h=0$ 时为 t13w [同盒合并 (1)](../../../20261211-scale-rigidity/capacity/loss.md)的另一证明。有背景时，$p,q$ 必须取在对应背景下的实际增量。

令 $\ell(s,t)=L(h+sP+tQ)$，$0\le s,t\le1$。若 $D\ge\min(p,q)/2$，由 $g_R(a+p+q)\le C$ 即得。否则写 $u(s)=\ell_s(s,1),v(t)=\ell_t(1,t)$，GHS 给
$$
    \ell_s(s,t)\ge u(s),\quad\ell_t(s,t)\ge v(t),\qquad
    \ell(s,t)\ge a+\int_0^s u+\int_0^t v .
$$
两积分在单位端点分别为 $p-D,q-D$。把这些下界用于 (1) 的 $-\ell_{st}$ 再积分，得到
$$
     D\ge c q_R(p-D)(q-D)\left[a+\tfrac12(p+q-2D)\right],
$$
给出 (5)。最后各份非负场逐个送到硬钉极限。对两份正距或相接的全正格胞并集，只要各并集容量有极限，[格胞稿](analytic.md)给 (5) 的相应传递。换到 $u_R\asymp1/g_R$ 的单位，在固定物理支撑盒内系数为正的常数。

## 后果

* [原格对面差 (4)](face.md)实际有同阶下盖。长方盒各边长在 $[c_0R,C_0R]$ 内，完整的两对面分别加厚 $h,k$ 层，$1\le h,k\le c_1 R$。由[盒长导数 (2)、(3)](slope.md)及抽列紧性，任何单层增量均一致可比于 $1/(R g_R)$，也可在原格用向前割线和长杆论证直接下盖。故 $p\asymp h/(R g_R)$，$q\asymp k/(R g_R)$，原盒 $a\asymp1/g_R$。代入 (5) 得
    $$
         D\asymp hk/(R^2 g_R).
    $$
    因此所有立方定标切线在正紧盒内的每个同轴二阶偏导严格负，且一致远离零。
* 由 (2)，在同一盒内加入任意宏观正荷，所有未消失的一阶响应都按同一严格比例受损。这里要求合并后的磁荷平方增量在 $q_R$ 单位下有正下界。该比较控制单一格宽上的屏蔽，不比较两条不同的尺度轨道。
