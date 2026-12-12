# 普通单站热浴在边上的可逆提升

**ising-05，条件证明。** 前两节是严格正的有限自旋表代数。末节用于临界原格的整张零面边际 $\pi$，取[原格热浴 (1)](../layer.md)和其中的严格自由壁幂为输入。与 07 [不可逆性 (3)](../../20261211-ising-c4-07-radial-comparison/shell/reverse.md)相容，该处研究的是物理一步 $T$。本文作用的是普通速率一单站热浴，不给物理一步附加可逆性。

## 一对站的代数

写 $D_i f=(f_{i+}-f_{i-})/2$，$P_i$ 为给定 $i$ 外全记录后的条件期望，
$$
 a_i=\operatorname{Var}_i(\eta_i),\qquad
 L=\sum_i(I-P_i)=D^*D,\qquad
 \mathscr E=\bigoplus_i L^2(\pi_{\ne i},a_i).
$$
边向量 $v_i$ 不读 $\eta_i$。$D^*v=\sum_i(\eta_i-P_i\eta_i)v_i$，$D^*_i$ 表和中一项。固定 $i,j$ 外的全部记录，将 $++,-+,+-,--$ 的条件概率依次记为 $A,B,C,D_0$。用 $E_{ij}$ 记四格平均，定义
$$
 \begin{gathered}
   w_i=E_{ij}a_i,\qquad
   m_{ij}v_i=\frac{E_{ij}(a_i v_i)}{w_i},\qquad
   l_{ij}=\frac{16}{A^{-1}+B^{-1}+C^{-1}+D_0^{-1}},\\
   d_{ij}=\Pr(\eta_j=+\mid\eta_i=+)-\Pr(\eta_j=+\mid\eta_i=-)
          =\frac{A D_0-BC}{(A+C)(B+D_0)} .
 \end{gathered}
$$
$d_{ij}$ 中继续给定其余记录。$m_{ij}$ 是第 $i$ 份边概率对 $j$ 的条件重抽。直接代入有
$$
 \begin{aligned}
  w_i d_{ij}&=w_j d_{ji},\\
  E_{ij}[a_i(v_i-m_{ij}v_i)^2]&=l_{ij}(D_j v_i)^2,\\
  D_i P_j f &=m_{ij}D_i f+d_{ij}m_{ji}D_j f,\\
  D_i D_j^* v_j
        &= (I-m_{ij})(\eta_j D_i v_j)-d_{ij}m_{ji}v_j .
 \end{aligned}                                                       \tag{1}
$$
核验如下。$w_i=4[AB/(A+B)+CD_0/(C+D_0)]$，给定四格后第 $i$ 份边概率下 $\eta_j$ 的两权正比于方括号内两项。于是方差一行成立，交换 $B,C$ 给 $w_j$，乘 $d$ 后分子相同。以 $p_\pm=\Pr(\eta_j=+\mid\eta_i=\pm)$，有 $m_{ij}\mathbf1_{\eta_j=+}=p_-+d_{ij}m_{ji}\mathbf1_{\eta_i=-}$，展开第三行两侧的四个函数值即可。末行取 $f=\eta_j v_j$ 用 $D_j f=v_j$ 和 $D_j^*D_j=I-P_j$。这里第一项用 $(I-m_{ij})$ 作用在整个括号上。

## 自伴与非负

令
$$
  (Gv)_i=\sum_{j\ne i}(I-m_{ij})v_i,\qquad
  (B_*v)_i=\sum_{j\ne i} d_{ij}m_{ji}v_j,\qquad K=I+G-B_* .
$$
$G$ 为各边剩余记录的热浴直和。由 (1) 有
$$
 \boxed{\begin{aligned}
   D L &= K D,\qquad K=K^*,\\
   \langle v,Kv\rangle_{\mathscr E}
     &=\|D^*v\|_2^2+\sum_{i<j}E_\pi[l_{ij}|D_j v_i-D_i v_j|^2].
 \end{aligned}}                                                       \tag{2}
$$
确实 $D_i D_i^*=I$，其余项用末行。交叉项 $\langle v_i,D_i D_j^* v_j\rangle_{a_i}$ 在固定外表下等于 $l_{ij}\overline{D_jv_i} D_i v_j-w_i d_{ij}\overline{m_{ij}v_i}m_{ji}v_j$，与 $G$ 的方差项相减即得。若表满足两站条件正关联，$B_*$ 逐项保正，因此
$$
   S_t=e^{-tK}\ge_{\rm pos} e^{-t}e^{-tG},\qquad
   D e^{-t L}=S_t D .                                                 \tag{3}
$$
顺序表示作用于任意非负边场后的逐点比较，由有界扰动级数逐项得到。$S_t$ 为自伴二次压缩，未声称它保一。

## 临界原格的无穷面

$L,G$ 取所有单站型和有限的最大型域，分别在原面与边空间闭合。本文用
$$
    c\le a_i\le1,\qquad 0\le d_{ij}\le C H_{ij},
                  \qquad H_{ij}=(1+|j-i|)^{-2p},\quad p>1 .         \tag{4}
$$
前者为有限能，后者由水平近邻边及两侧半空间产生的两站对数交叉比。固定其余底面后非相邻两点的交叉比对数在每侧是对两根第一层场上求混合偏导再积分，即有号场下截断二点的积分。用[给定平面的自由二点上盖](../layer.md)，近邻用常数。水平相邻另有来自直接键的严格正下界。原面单站条件概率有连续版本，对固定站的有限组条件表也一样，因水平近邻有限，半空间中远边界对有限根的影响由去场全格零临界磁化控制，见[无限体积](reveal.md#无限体积)。

由条件 Jensen 和 (4)，$B_*$ 有界自伴，删去 $|i-j|>R$ 后算子范数误差至多 $C\sum_{|j|>R}H_{0j}$。有限更新集 $\Lambda$ 上在 $\pi$ 下固定外部记录，仅用 $i,j\in\Lambda$ 作上面全部求和。随 $\Lambda$ 穷尽，$L_\Lambda$ 及各记录热浴单站型单调上升到最大型，半群、预解式强收敛。可直接对 $(1+L_\Lambda)^{-1}$ 最小化 $\|v-f\|^2+\langle v,L_\Lambda v\rangle$。每个固定截断的下半连续性给弱聚点的下界，极限解自身作测试给反向和强收敛，再用预解式多项式一致逼近 $e^{-tL}$。$G$ 同理。将有限集外的边先独立保留单位对角，$B_{*,\Lambda}\to B_*$ 强，由有界扰动级数得 $S_{t,\Lambda}\to S_t$ 强，保留 (2) 的非负性和 (3) 的保正比较。若 $f$ 在 $L$ 的型域，截断梯度右端强收敛，左端逐个固定 $i$ 用 $D_i$ 的二次有界性，得到 (3) 的交织。

若 $v$ 在 $G$ 型域，(2) 第二行亦成立。先取有限位置支撑，有限更新集公式给 $\|D^*v\|^2$ 与保留两站项，增大更新集时支撑外的新项补入 $D_jv_i$ 的平方，得到 (2)。再取位置截断，在 $G$ 型范数收敛，因 $G$ 不换位置。由 (2) 的非负和式，$D^*v$ 及全部反对称差同为二次极限，$D^*$ 闭，证毕。

## 固定边的混合上盖

对 $j,k\ne i$，$m_{ij}$ 的单站正概率在翻正 $k$ 时绝对变化至多 $C(H_{jk}+H_{ik})$。以下需要更强的
$$
             |\operatorname{osc}_k m_{ij}\mathbf1_{\eta_j=+}|
                            \le C H_{jk}+ C\min(H_{ik},H_{ij}).      \tag{5}
$$
四格的单站条件概率在翻 $k$ 时分别按 (4) 改变，四格表由这些正概率在统一紧区间内光滑决定，给前一上盖。另一方面 $m_{ij}$ 的正概率夹在 $p_\pm$ 之间，二者差至多 $C H_{ij}$，故亦有 $C(H_{jk}+H_{ij})$。由 $p>1$ 虽得行列和有界，但后续二次范数只需对称的可和主核及紧尾约束。
