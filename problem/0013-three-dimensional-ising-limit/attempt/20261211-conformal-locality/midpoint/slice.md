# 真实二次剖面在匹配软片的压缩

Lacia。采用[匹配横环 (1)–(10)](../disk/ring.md)、[旁观横坐标 (1)](soft.md)、08 [二次剖面截断 (1)–(5)][tight]及各自前提。模型与匹配横环稿相同。题定实际磁切线可以随列改变。下文只用一条预先选定的尺度列 $R_i\to\infty$。

## 结论

令 $b'=R_i^2 b$，$k'=R_i k$，仍以 $\mathcal S$ 表 $a,b'$ 的上端谱紧空间，$\mathcal P$ 表原能量及 $Q_i=b_i(Y_i^2+\Lambda_i^2)$ 上端谱紧的空间。取
$$
   \mathcal S_*=\mathcal S\cap\mathcal P\cap\mathbf1_{b'_s>0}\mathcal S,
       \qquad J:\mathcal H_X\otimes\mathcal S_*\longrightarrow\mathcal P
$$
为匹配横环稿的等距限制。其像在 $\mathcal P$，因为 08 [二次剖面截断][tight]给出到 $\mathcal P$ 的投影与磁局域列的交换。按[软横坐标](soft.md#旁观空间的表示)及其构造，写
$$
 \begin{gathered}
     \mathcal H_X\otimes\mathcal S_*=L^2(\mathbb R_Z;\mathcal D),
       \qquad p=-i\partial_Z,\qquad G_s=\sqrt{b'_s}\, Z ,\\
     2a J=J(p^2+H_0),\qquad H_0=2a_X+A_s\ge0 .
 \end{gathered}
$$
其中 $p=k'/\sqrt{b'}=k/\sqrt b$，$b'_s,H_0$ 只作用在 $\mathcal D$ 上且强对易。$Q$ 为原列 $Q_i$ 在 $\mathcal P$ 上的自伴极限。

存在 $\mathcal D$ 上一份归一化正算子值测度 $K(ds)$，支于 $s\ge0$，使每个有界 Borel 函数 $h$ 满足
$$
  \boxed{\qquad
       (J^*h(Q)Jv)(Z)=\left(\int h(Z^2+s)\,K(ds)\right)v(Z).
       \qquad}                                                       \tag{1}
$$
$K$ 的各项与 $b'_s$ 强对易。这里没有要求 $K$ 是投影值。与单向的[软支撑 (2)](soft.md#断言)相比，(1) 对所有横位置都采用同一份余量测度。

## 环窗给出质心

在新单位记非负环窗的荷为 $F_i(g)=H'_g$，其在 $\mathcal S_*$ 上的实现为 $F_s(g)$。后者与 $Q_s$ 对易，故该限制合法。令环窗单调逼近 $\mathbf1_{\mathbb R\setminus\{0\}}$，则
$$
                        F_s(\mathbb R\setminus\{0\})=b'_s .           \tag{2}
$$
事实上在 $0<b'_0\le b'_s\le B$ 上，$Q_s$ 的紧性给出大横坐标的紧性。新单位下横位置是 $Y'+x'=Z/\sqrt{b'_s}+x'$，内部坐标 $x'$ 的读数不含 $Z$。对固定紧支有界外波，把 $|Y'+x'|\le\epsilon$ 的概率先在 $Z$ 上积分，可用 $2\sqrt B\,\epsilon$ 乘外波上确界平方控制，与内部位置无关。在原列的稍宽 $b'$ 带逐项作此估计即可。由有限和稠密及上界 $B$，零点没有质量。再穷尽 $b'_s$ 的正紧带得 (2)。用 $Q_s$ 的谱带控制一阶矩的尾，在 $b'_s$ 正紧带上由同一极限得
$$
                  F_s(y')=G_s .                                    \tag{3}
$$
这里用原列恒等式 $F_i(y')=b'Y'$ 和 $|F_i(y'\mathbf1_{|y'|>L})|\le Q_i/L$。在零点附近删去长度 $\epsilon$ 的窗至多损失 $B\epsilon$。

写 $K_h=J^*h(Q)J$。因为各环的有界演算约化 $J$ 的像且与 $Q$ 对易，$K_h$ 与所有 $F_s(g)$ 强对易。由 (2)–(3)，$K_h$ 与 $b'_s,Z$ 强对易。下文取 $0<b'_0\le b'_s\le B$。只需在这些带上证明公式。

## 质心逼近的图收敛

取 $l_{m,\pm}(y')=(\pm y')_+\eta_m(y')$，其中 $0\le\eta_m\le1$ 光滑，在 $m^{-1}\le |y'|\le m$ 为一，在 $|y'|\le1/(2m)$ 及 $|y'|\ge 2m$ 为零。取两边的固定形状伸缩，故 $|l_{m,\pm}'|\le C$。记 $F_{i,\pm}=F_i(l_{m,\pm})$，取实 $r$，$\chi$ 实紧支光滑、在零附近为一。令
$$
       W_{i,m}=\exp\big(ir(F_{i,+}-F_{i,-})\big)
                      \chi(F_{i,+}/m)\chi(F_{i,-}/m) .
$$
$W_{s,m}$ 用匹配环的实现。对每个固定 $m$，$W_{i,m}$ 保持 $\sqrt a$ 图且有共同上盖。确实 $|l_{m,\pm}'|^2\le C_m l_{m,\pm}$，据[匹配环 (2)](../disk/ring.md#先按剖面参数涂抹)的链式，截去高端后导数代价有界。下文写 $H_i=2a_i$，$H=2a$，$H_J=p^2+H_0$。按型令
$$
                 \Gamma_i(A,B)=\tfrac12[A,[H_i,B]].
$$
对 $F_i(g),F_i(l)$ 的结果为 $F_i(g'l')$，对 $Q_i,F_i(g)$ 则为 $2F_i(y'g')$，因为 $Q_i$ 在新单位仍是 $H'_{y'^2}$。这些链式先在原列各固定 $b'$ 带用，再以图上盖撤带。

取 $v\in\operatorname{Dom}H_J$，先使物理 $b$ 有上盖。令 $v_i$ 为 $Jv$ 的代表，$H_i v_i$ 强代表 $JH_Jv$，即普通超积中代表该向量。这可用缓增的能带截断选取。则迭代极限下 $W_{i,m}v_i$ 在 $\sqrt H$ 的图中代表 $J e^{irG_s}v$，$W_{i,m}^*v_i$ 亦同。具体为
$$
 \begin{aligned}
       [W_{i,m}v_i]&=J W_{s,m}v\longrightarrow J e^{irG_s}v ,\\
       \lim_{m\to\infty}\lim_\omega
              \|\sqrt{H_i}W_{i,m}v_i\|^2
          &=\|\sqrt{H_J} e^{irG_s}v\|^2 .                          \tag{4}
 \end{aligned}
$$
首式由横环交织和 (3)。为证第二式，先给 $W_{i,m}$ 写成实部与虚部之和。对任意实部、虚部的实线性组合 $C_i$，有
$$
    \|\sqrt{H_i} C_i v_i\|^2
       =\Re\langle H_i v_i,C_i^2v_i\rangle
                     +\langle v_i,\Gamma_i(C_i,C_i)v_i\rangle .      \tag{5}
$$
第一项直接传递。第二项按链式是 $\sum_\pm(\partial_\pm C_i)^2 F_i(|l_{m,\pm}'|^2)$，两支导数支撑不交。固定 $m$ 时这是有界的环演算，因 $F_i(|l_{m,\pm}'|^2)\le C_m F_{i,\pm}$，并且可以在共同谱满足的这个约束上作有界连续延拓。传到 $\mathcal S_*$ 后，$F_s(|l_{m,+}'|^2+|l_{m,-}'|^2)\to b'_s$ 强，由 (2) 和导数的一致有界。若 $c(G_s)$ 是 $C_i$ 对应的极限实函数，则 (5) 右端的迭代极限为
$$
          \Re\langle H_J v,c(G_s)^2 v\rangle
                    +\langle v,b'_s |c'(G_s)|^2v\rangle
                  =\|\sqrt{H_J} c(G_s)v\|^2 .
$$
末步用自由轴。普通收敛已知，图范数等号意味着高能尾无损。确切地先乘 $H_i$ 的固定有界连续截断，平方范数的极限已由首式确定，再由总平方范数的等号控制余尾。于是两份实函数各自强图收敛，复线性相加给 (4)。只用有限带极限的下半连续性，单独不能得到这一步。

## 混合双对易子

取 $h\in C_c^\infty(\mathbb R)$ 实，按原列链式
$$
       [W_{i,m},[H_i,h(Q_i)]]=
            4h'(Q_i)\sum_{\pm}\partial_\pm W_{i,m}
                                      F_i(y' l_{m,\pm}') .          \tag{6}
$$
固定 $m$ 后右端为有界联合演算。例如在 $h'$ 的支撑上，$|F_i(y'l_{m,\pm}')|\le C_m Q_i$。对 $J$ 两槽可先将环的有号部分截在足够大带，利用共同谱关系后再按交织传递。$F_s(y'l_{m,\pm}')$ 在一阶矩紧带上逼近相应的半轴一阶矩，与 (3) 同理。对一般输入用 $h'$ 的支撑和
$$
      |F_i(y'l_{m,\pm}')|
        \le\sqrt{Q_i}\,\sqrt{F_i(|l_{m,\pm}'|^2)}
$$
在 $J$ 的像上的上盖即可。这可先在固定 $m$ 上截后一环，再由 $F_s(|l_{m,\pm}'|^2)\le C B$ 去掉。故右端的压缩依次取极限为 $4ir e^{irG_s}G_s K_{h'}$。

左端在两槽 $v_i,w_i$ 间展开为
$$
 \begin{aligned}
       &\langle H_i W_{i,m}^* v_i,h(Q_i)w_i\rangle
         -\langle h(Q_i)W_{i,m}^*v_i,H_iw_i\rangle\\
       &\quad-\langle H_i v_i,h(Q_i)W_{i,m}w_i\rangle
         +\langle h(Q_i)v_i,H_i W_{i,m}w_i\rangle .
 \end{aligned}
$$
首、末两项按半阶图读。$h(Q_i)$ 有共同半阶图上盖，故两项各由 (4) 的强图极限传递。中间两项只需普通收敛。这就证明
$$
      [e^{irG_s},[H_J,K_h]]=4ir e^{irG_s}G_s K_{h'} .                \tag{7}
$$
对 $Z$ 取紧支光滑外波、$H_0$ 有上盖的内波，两槽在 $r=0$ 求导。因 $K_h$ 与 $G_s$ 强对易，得到
$$
        [[G_s,H_J],K_h]=4G_s K_{h'},\qquad
               [\partial_Z,K_h]=2Z K_{h'} .                        \tag{8}
$$
第二式使用 $[G_s,H_J]=2\sqrt{b'_s}\,\partial_Z$，并消去正紧带上的 $\sqrt{b'_s}$。最后一式按分布读，故可直接撤去内部能量截断。

## 重建余量

取 $h(q)=e^{itq}$，先乘在 $[-N,N]$ 为一的伸缩窗，用共同有界导数和紧支 $Z$ 测试在 (8) 中送 $N\to\infty$。可得
$$
             J^*e^{itQ}J=e^{itZ^2}\otimes K(t) .                    \tag{9}
$$
确实左端乘 $e^{-itZ^2}$ 与 $Z$ 及 $\partial_Z$ 均对易，故只在重数因子上作用。$K(t)$ 强连续且 $K(0)=1$。在 $J$ 与全部 $h(Q)$ 生成的闭空间中，$Z$ 由 (2)–(3) 的环演算恢复，且与 $Q$ 强对易。更具体，先以 $h(Q)Jv\mapsto h(Q)J e^{irZ}v$ 定义酉群，由 $K_h$ 与 $Z$ 强对易知其等距及强连续，记生成元为 $Z_*$。因而 $J^*e^{it(Q-Z_*^2)}J=1\otimes K(t)$。由谱定理及 Fourier 唯一性，其谱投影的压缩正是 $1\otimes K(ds)$ 的积分，给 (1)。若 $K(( -\infty,-\epsilon))\ne0$，在 $|Z|<\sqrt{\epsilon/2}$ 取非零外波即可与 $Q\ge0$ 矛盾，故支在非负轴。穷尽 $b'_s$ 带即得全式。

**限度。** (1) 将 $J$ 与 $h(Q)$ 生成的空间认成一根自由横轴张量一份余量测度的最小扩张。它没有证明全空间的能量平移约化这份扩张。仅凭压缩，不能将 $J^*h(Q)$ 从任意输入上换成 $K_h J^*$。

[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
