# 根法向的分区权与径向局部化

本端 ising-c4-01。候选。固定实际磁切线 $Z$ 任意正单位，非负有界紧支体窗 $f$。在第 $n$ 个正根定为一时，写
$$
          M(v)=E e^{i Z(v)},\qquad
          \alpha(a)=D M(f)[a]/D M(f)[f],\qquad \alpha(f)=1 .
$$
这是一个正线性泛函，按[有界密度的简单根](../terminal/measure.md)与正向实线穿越理解。欲避免任何可测端点问题，可先用固定光滑的 $f$，只在划分时取有界可测的各片。导数是有限测度，因固定密度下 $Z(a)$ 的二次范数连续。使用[局部衰减稿](../walk/attenuation.md)的单腿思路，新增的是分别改变每块的复参数，保留每个外块自己的法向权。

## 分区的平方根估计

写 $f=B+\sum_{j=1}^m C_j$，各份非负，$F(B)<1$，其中 $F$ 为正首根倒数。记
$$
               K_B(a,b)=-D^2\log M(B)[a,b].
$$
则对任意非负 $a$，
$$
       \boxed{\qquad
          \sqrt{\alpha(a)}\le
                     \sum_{j=1}^m\sqrt{K_B(a,C_j)\alpha(C_j)} .
       \qquad}                                                     \tag{1}
$$
可用有限图，亦可用可数划分。$B=0$ 时 $K_0$ 正是普通二点配对 $G$。单个外窗时复现[单腿留数界](../walk/attenuation.md#由实移根的留数控制)。

**证明。** 任取常数 $d_j>0$，将开上半平面送入自身的实分式
$$
              z_j(z)=\frac{z}{d_j+(1-d_j)z}
$$
固定零和一，导数分别为 $1/d_j$ 和 $d_j$。考虑
$$
             L(z)=-D_a\log M\left(B+\sum_j z_j(z)C_j\right).
$$
在开上半平面 $L$ 全纯，虚部非负。确实，有限正图上各真实外场的实部非正，单站分式与 Lee–Yang 给各站磁化实部非正。对实际切线用紧开收敛及 Hurwitz，分母非恒零由零处 $M(B)>0$ 保证。零和一的分式均无奇点。$L(0)$ 实，且
$$
       L'(0)=\sum_j K_B(a,C_j)/d_j,\qquad
         L(z)=\frac{\alpha(a)}{\sum_j d_j\alpha(C_j)}
                           \frac1{1-z}+O(1)\quad(z\to1).
$$
若外片法向总量为正，上半平面的正虚部表示给后一系数不超过 $L'(0)$。也可用两点 Schwarz–Pick 矩阵，点取 $i y,1+i y$ 后送 $y\downarrow0$。

在一般密度情形，若 $\alpha(\sum C_j)=0$，先将 $B$ 改为 $(1-\epsilon)B$ 并追加外片 $\epsilon B$。该组的外片法向和正。仍用上面的计算并优化后送 $\epsilon\downarrow0$。因 $F(B)<1$，$K_{(1-\epsilon)B}$ 收敛且额外项趋零。实际上取 $a=f$ 即可排除原来外片法向总量为零。

取两项乘积
$$
             \left(\sum_j d_j\alpha(C_j)\right)
                         \left(\sum_j K_B(a,C_j)/d_j\right)
$$
的下确界，得 (1)，零项取极限处理。可数份时将余尾先合为一份，此份法向及 $K_B$ 配对趋零。

## 一枚固定中心的全部壳

任选中心 $o$。将 $f$ 限在 $2^j\le |x-o|_\infty<2^{j+1}$ 得 $u_j$，$j\in\mathbb Z$。设 $F(f)\le H$，其中 $H\ge1$。对 $0<\delta<1$、整数 $l\ge8$，记
$$
       \mathcal B_l=\left\{i\in\mathbb Z:
                   F\left(\sum_{|j-i|\le l}u_j\right)\le1-\delta
                    \right\}.
$$
则有常数只依赖模型、$H,\delta$ 的估计
$$
        \boxed{\qquad
             \sum_{i\in\mathcal B_l}\alpha(u_i)
                         \le C \exp(-c\sqrt l).
        \qquad}                                                     \tag{2}
$$
特别对任意 $\delta>0$ 存在固定 $l$，使
$$
    \boxed{\qquad
       (1-\delta) F(f)\le
                     \sup_i F\left(\sum_{|j-i|\le l}u_j\right).
       \qquad}                                                      \tag{3}
$$
此处用 $f/F(f)$ 和第一根，常数不依赖窗、中心、质量或方差。有限个中心各自都可用同一 $l$。(2) 给的是**法向权的总损失**，不会随壳数增长。

## 选壁

写 $g(r)=\sqrt{K_Z(r)}$，其中 $K_Z(r)$ 指无场二点核。由[三点能量下盖](../../20261211-ising-c4-09/limit.md#反向与比值)，任意球的质量至多 $C H/g(r)$。故对 $|j-k|\ge2$，
$$
               G(u_j,u_k)\le C H^2\,2^{-\alpha_0|j-k|},
                                                                    \tag{4}
$$
其中 $\alpha_0>1/2$ 为滑动下幂，滑动上幂记为 $\beta<3/4$。固定 $i\in\mathcal B_l$，取内、外壁半径分别在
$$
           [2^{i-l},2^{i-l+1}],\qquad [2^{i+l},2^{i+l+1}]
$$
内，使两壁间的限制窗 $B$ 与余窗之间有
$$
                    G(B,f-B)\le C H^2 .                            \tag{5}
$$
具体地，在任一 $[R,2R]$ 上均匀取半径。两侧不相邻的二幂层的总费用由 (4) 几何求和。两点都在半径 $4R$ 内、互距 $d\le C R$ 时，恰被分开的概率至多 $C\min(1,d/R)$。按距离分二幂层，固定一点的其余积分至多
$$
                C H\sum_{r\le C R} g(r)\min(1,r/R)
                                  \le C H g(R),
$$
因 $\beta<1$。再乘总质量上盖即得随机半径的平均。两壁分别取好值即可。令 $C_j$ 为 $u_j$ 在壁外的部分，只有 $|j-i|\ge l$ 才可非零。$B$ 含整个 $u_i$ 且 $F(B)\le1-\delta$。

## 一内一外的虚二点

对每个外片 $C_j$，置 $m=|j-i|\ge l$，有
$$
            K_B(u_i,C_j)\le C_{H,\delta}\exp(-c_{H,\delta}\sqrt m).
                                                                    \tag{6}
$$
先看级数 $K_{t B}(u_i,C_j)$，按[双流删域 (2)–(3)][delete]全部非零系数都是非负，且只含偶次。取固定 $t_+>1$ 使 $t_+(1-\delta)\le1-\delta/2$。由 $u_i\le B$ 与单腿正实部表示，
$$
  K_{t_+ B}(u_i,C_j)\le K_{t_+ B}(B,C_j)
          \le\frac{1+t_+^2 F(B)^2}{(1-t_+^2 F(B)^2)^2}G(B,C_j)
          \le C_\delta H^2 .                                      \tag{7}
$$
中间一步可由 $-D_{C_j}\log M(tB)/t$ 是形如 $(1-t^2 x)^{-1}$ 的正混合、质量 $G(B,C_j)$、$0\le x\le F(B)^2$ 直接微分，见[单腿正实部表示][pick]。因此 $t=1$ 处 $2k$ 阶以上尾至多 $C_\delta H^2 t_+^{-2k}$。

低阶分别估计。取 $k\ge0$，该系数除去固定的两腿 $u_i,C_j$ 后有 $2k$ 个 $B$ 槽。若 $m\ge 32(k+1)$，可在两端之间预放 $2k+1$ 个不交的整层间隔，各至少有 $c m/(k+1)$ 层。按壳拆开各个 $B$ 槽，至少有一段空着。固定一条空段，令 $U,V$ 为 $f$ 在空段内侧和外侧的限制。两端分属不同组。由 (4) 求和，
$$
          G(U,V)\le C H^2 2^{-c'\,m/(k+1)} .
$$
每项均非负，因此所有带这段空隙的系数之和至多
$$
      2(2k+1)\big\{S_{2k+2}(U+V)-S_{2k+2}(U)-S_{2k+2}(V)\big\}.
$$
这里 $S_d=\sum\lambda_j^d$。系数由 $-\log M(t f)=\sum_{r\ge1}t^{2r} S_{2r}(f)/r$ 作两次极化得到，指定槽属于两组的项全在混合差中。拆成可数壳时也可先截断再送极限。

上述花括号由[块表示 (5)](block.md)上盖于 $C^{2k+2} H^{2k}G(U,V)$。事实上把 $T$ 写成块对角部分与副对角部分的和。$\frac12\operatorname{Tr} T^{2k+2}$ 去掉纯块对角项后，每个非零词至少含两次副对角，把这两项用 Hilbert–Schmidt 范数，其余项用算子范数至多 $F(U+V)\le H$。也可用[无穷维精确表示](../audit/block.md)。对 $2k+1$ 个可能空段求和，低阶系数至多
$$
                  C_H^{k+1} 2^{-c'\,m/(k+1)} .
$$
取 $k\le c_H\sqrt m$，$c_H$ 充分小，求和后为 $C_H e^{-c_H'\sqrt m}$。余尾用 (7)，小 $m$ 调整常数，得 (6)。

## 对全部壳求和

用 (1) 于每个 $i\in\mathcal B_l$ 所选的两壁，外片始终由同一批 $u_j$ 切出。因而
$$
 {\bf1}_{i\in\mathcal B_l}\sqrt{\alpha(u_i)}
     \le C\sum_{|j-i|\ge l}e^{-c\sqrt{|j-i|}}
                                          \sqrt{\alpha(u_j)} .
$$
右侧为序列卷积，核的一次范数至多 $C' e^{-c'\sqrt l}$。取二次范数，$\sum\alpha(u_j)=1$，便得 (2)。取 $l$ 足够大，至少一枚有法向质量的壳不在 $\mathcal B_l$，得 (3)。

## 边界

(3) 允许在每个给定中心舍弃很近和很远的部分，仅留下有限个相邻二幂层。保留层的实际半径以及相对于窗内其它中心的位置可以随窗改变。它不能单独排除遍布整盒、每个尺度的单球质量都小的[弥散替换](../../20261211-ising-c4-09/cascade.md)。

[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
