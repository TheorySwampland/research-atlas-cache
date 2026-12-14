# 移动割面的比较、固定弦长单调性和严格的一阶零点

沿用[折叠](ftwist.md)、[清洁极限](ftlocal.md)、[角比较](ftangle.md)的候选前提及 $C(r,s,t;\varphi)$ 的记号。以下为纸面候选，不要求有伸缩极限。先在一条指定的联合实现列上工作。

## 1　割的细节可以抹去

取支在 $z>0$ 紧部的有限个非负光滑窗，读归一化后的 $S,P$。把 $q_0$ 换成任意 $q\in[-1,1]$，只在 $|x|\le hR$ 内变化，允许无限长、逐站依赖。则任意固定矩在原实现列上的差的绝对值满足
$$
        \limsup_{R\to\infty} |\Delta E[S_I P_J]|
                         \le C_{\epsilon,I,J} h^{1-\epsilon}
                \quad(0<h<1,\ 0<\epsilon<1).                      \tag{1}
$$
纯 $S$ 或纯 $P$ 可以去掉 $\epsilon$。特别，任意宽度 $o(R)$ 的这种修饰都不改变离轴的扭线极限。

证明。取两个相反方向整格平移 $\lceil hR\rceil+1$ 的标准阶跃把两份 $q$ 夹在中间。按[折叠第 3 节](ftwist.md)同时单调耦合，给定无号资料后，$S_I$ 的条件均值 $U$ 是一组非负系数乘簇奇偶示性量的和，沿耦合递增；$P_J$ 的对应量 $V$ 递减，混合矩为 $E UV$。最外两端 $U$ 的期望差在极限中为 $O(h)$，因为整格平移只平移全部光滑窗，望远镜后用一致矩界。$V$ 同理。任意中间量和最外量在每个有限 $L^p$ 有共同上盖，按条件 Jensen、Hölder 及[有号矩界](ftlocal.md)即可。以 $U_\pm,V_\pm$ 表各自的最大最小值，混合差至多
$$
                E[(U_+-U_-)V_+]+E[U_+(V_+-V_-)] .
$$
把差项的 $L^1$ 和高阶范数插值到略大于一的幂，再用 Hölder 即得 (1)。可先在共同有限自由盒证明耦合不等式，再耗尽。一般光滑窗拆为非负光滑窗之差。窗横过折叠面可按绝对二点上盖去掉一条窄带，再从两侧逼近。这一结论约束的是过面键，未把管内所有键都放开。

## 2　两份配对同时比较

上半空间两点 $v,w$ 的同侧二点为 $C_{\rm same}$，反射第二点后为 $C_{\rm cross}$。两点同时沿正 $x$ 平移，等于把阶跃向左移动，故 $E S_vS_w$ 非减，$E P_vP_w$ 非增。以 $D=\partial_{x_v}+\partial_{x_w}$ 记平移导数，有
$$
                       D C_{\rm cross}\ge |D C_{\rm same}|.          \tag{2}
$$
先用非负小窗作有限平移，取连续极限再去窗，互异点的导数存在由[清洁稿](ftlocal.md)。这是两个不同角构型的约束，强于只看跨侧的符号。

以 $0<\psi<\varphi<\pi$ 固定跨侧与同侧角差，分别令上面两点的角为
$(a,b)=((\varphi+\psi)/2,(\varphi-\psi)/2)$ 以及交换后的 $(b,a)$，半径按原顺序保持 $r,s$。记
$$
 \begin{split}
 L_\theta&=\cos(\theta/2)(\partial_r+\partial_s)C(\theta)
        -\sin(\theta/2)(1/r+1/s)\partial_\theta C(\theta),\\
 M_\theta&=-\sin(\theta/2)(\partial_r-\partial_s)C(\theta)
        -\cos(\theta/2)(1/r-1/s)\partial_\theta C(\theta).
 \end{split}
$$
第一种构型的 (2) 为
$$
  \cos(\psi/2)L_\varphi+\sin(\psi/2)M_\varphi
        \ge |\cos(\varphi/2)L_\psi+\sin(\varphi/2)M_\psi|.
$$
第二种构型将两个 $M$ 的符号同时反转。这由单腿 $\partial_x=\cos a\,\partial_r-(\sin a/r)\partial_a$ 及 $C$ 关于角差的偶性直接给出。加两式得
$$
                 \frac{L_\varphi}{\cos(\varphi/2)}
                    \ge \frac{|L_\psi|}{\cos(\psi/2)}.               \tag{3}
$$
特别左边非负并随角度递增。

## 3　角导数沿固定弦长非增

令
$$
   y=\cos(\varphi/2),\qquad
   F(r,s,t;y)=C(r,s,t;2\arccos y),\qquad
   b(y)=(1-y^2)/y,\qquad A=(1/r+1/s)/2 .
$$
在 $0<y<1$ 定义
$$
              \mathcal D=\partial_r+\partial_s+A b(y)\partial_y.
$$
由 (3)，$\mathcal D F\ge0$ 且 $\partial_y\mathcal D F\le0$。乘以 $b$ 后得到
$$
    \boxed{\qquad \mathcal D F\ge0,\qquad
          \mathcal D H\le0,\quad H=b(y)\partial_y F>0.\qquad}       \tag{4}
$$
这里 $b\partial_y$ 与 $\mathcal D$ 对易，严格正号来自[角比较 (2)](ftangle.md)。特征线为
$$
     r\mapsto r+l,\quad s\mapsto s+l,\quad
             w=4rs(1-y^2)\ \text{不变},\quad t\ \text{不变}.
$$
特别总距离平方 $d^2=t^2+(r-s)^2+w$ 保持不变。用 $F$ 在 $(r,s,t,w)$ 坐标下的表示，$H=-2w\partial_w F$。两种单调性一起说明，半径同时增加所得的二点增量非负，并且随 $w$ 非减。反向把 $w$ 送到 $4rs$ 对应一条正好穿轴的弦。

向远处沿特征线平移，$F\to G_X(d)$，因为[角比较 (1)](ftangle.md)中 $B(\pi)\to0$。$H$ 的极限也是相应的真空值 $-w G'_X(d)/d$。一种证明是对紧 $w$ 区间先积分，用 (4) 及 $F$ 的极限得几乎处处识别。为得逐点，可将两点摆到角度 $\pm\varphi/2$，再把第一点所在径向方向作为局部坐标轴，平移第一点到原点，第二点坐标为
$$
          (t,\ s-r-w/(2r),\ \pm\sqrt{sw/r-w^2/(4r^2)}) .
$$
固定 $w>0$ 时，坐标及其 $w$ 导数均有极限。固定大小的清洁盒随 $l$ 远离轴，外表对内区的影响由[原格 (1)](ftwist.md)趋零，局部磁矩统一可积。[清洁稿 (2)](ftlocal.md)和真空局部解析给固定分离构型的导数一致界，故内区磁核与一阶导数均趋真空。可沿整段使用围绕两点的一个大清洁盒，先取固定盒再扩大。由此也得到非负总量式
$$
      H+\frac{w G_X'(d)}d=\int_0^\infty(-\mathcal D H)(l)\,dl .
$$
改变的是线与两点的几何关系，未同时放大 $d$。所以这条真实单调性仍不能当作体 RG 的单调性。

## 4　对径处恰有一阶零点

任取 $r,s>0$ 和实数 $t$，即使 $r=s,t=0$ 也允许。$F$ 在 $y=0$ 实解析且为奇函数，因为对径构型互异、绕线一周反号。则
$$
                     \boxed{\quad -\partial_\varphi C(r,s,t;\pi)>0 .\quad}    \tag{5}
$$
若不然，由正性有 $F_y(r,s,t;0)=0$。从 **这个** 对径构型出发，取 $w=4rs$ 沿 (4) 的正向特征走 $l>0$，则 $y(l)^2=1-rs/((r+l)(s+l))\asymp l$。联合解析和奇性给
$$
         F_y(r+l,s+l,t;y(l))=O(l+y(l)^2)=O(l).
$$
于是 $H(l)\to0$ 当 $l\downarrow0$。但 $H$ 在这条特征上既严格为正又非增，矛盾。证毕。只用 $\varphi$ 的严格单调性无法排除三次过零；这里发挥作用的是原格上两通道在两组不同角度之间的联合约束。
