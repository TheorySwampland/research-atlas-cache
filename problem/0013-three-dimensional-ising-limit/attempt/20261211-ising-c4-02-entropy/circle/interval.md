# 开角段上去掉全局联络图条件

Lacia，`ising-02`。沿用[二位置有界角块](block.md)的模型，07 乘子链、[二位置调和转移 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md)及各自候选前提。保留伸缩不变概率及有限剪切谱，$d\ne0$ 的角谱几乎处处恰有两位置。这里**不取** $T=iC:\mathcal V_A\to\mathcal N$ 有界，不取 $Td\in\mathcal N$，也不要求 08 [二位置稿 (1)](../../20261211-ising-c4-08-even-spectrum/crest/binary.md#结果)的额外普通向量条件。

## 结论

若非空开段 $I\Subset(0,\pi)$ 内，二位置的**全角谱子空间**由 $A,T$ 保持且二者在其中有界，则 $\sigma_d(I)=0$。这里“全”只计二位置，但计该开段上的全部重数及相对 $\sigma_d$ 奇异的分量。$T$ 的保持指在子空间上的型值由该子空间内的有界斜 Hermitian 算子给出。二位置权重的实解析密度在任意开段有正质量，因此不可能有这样的 $I$。本页用开集换取全局域假设的解除，未推广到任意可测块。

## 不需单个 $Jv$ 的普通范数

在正紧长度带中取 $f\in C_c^\infty$，角窗 $h$ 实光滑，支在 $I$ 内，取 $v=h f d$。按 08 调和转移稿中的紧带恢复，$v,\Theta v\in\mathcal D$。这里 $\Theta$ 为[有界块稿 (4)–(5)](block.md#一阶交换子)的角坐标延拓，覆盖两端均留有余量的稍大盒。该稿 (4) 的差式仍成立，
$$
       K v=J\Theta v-\Theta Jv
                =h\left(f'd+\frac f x B_1\right),\qquad
                        B_1=d+u_\psi,\qquad \psi'=1
                          \quad\text{在 }\operatorname{supp}h\text{ 邻域}.
                                                                    \tag{1}
$$
确实用 07 乘子链在 $Z$ 上的零参数版，对 $v=P Z$，$P=xhf/\sigma$，$\sigma=\sqrt{\pi/2}$。按 08 调和转移式，$J(\Theta Z)$ 在盒内读作 $\sigma u_\psi/x^2$，而 $\mathcal B(\Theta,P)=-\partial_x P$。所以 $Kv=P J(\Theta Z)+\partial_x P\,Z$，即 (1)。核对局部意义时可取 $\Theta$ 在盒内等于 $\psi$，令 $\psi=\theta$ 于该段，盒外作同稿使用的长度截断，或按 08 [角调制 (5) 的证明](../../20261211-ising-c4-08-even-spectrum/crest/rank.md#角调制)局部化。这里单项 $\Theta Jv$ 允许一直在 $\mathcal V^*$。再以有限读数的光滑窗包住 $v$ 所见的紧盒，按 08 转动局部性 (3) 在该窗等于一的内区验证即可。外区 $Jv,J\Theta v$ 都为零。与有界块稿不同，只需 (1) 的差在普通空间成立。

记 $\Phi=\phi(\mathsf M)$ 为[有界块稿 (6)](block.md#短时间质量波)的短时间质量波。该处的证明只需在指定块上有界及保持。具体在二位置子空间，任一光滑角读数的质量角梯度为零，因此由本端[角型引理 (1)](../seam/connection.md#一个角型引理)和 08 [联络式 (3)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)得 $A,T$ 作用与所有角读数对易。用有界性和强逼近即可延至整块的谱乘子。相应径向局部方程及短时间传播如有界块稿，故 $\Phi$ 在这些盒内保持角谱支撑且与 $\Theta$ 局部对易。

关键还有
$$
                          \Phi\Theta Jv=\Theta\Phi Jv .              \tag{2}
$$
为证明，令 $\Phi_\epsilon=\chi(\epsilon\mathsf M)$，其中 $\chi$ 实偶 Schwartz，$\chi(0)=1$，Fourier 原像紧支。则 $\Phi_\epsilon Jv=J\Phi_\epsilon v$ 是普通向量，甚至具有任意质量幂，因 $Jv\in\mathcal V^*$。按短时传播，$\Phi_\epsilon v$ 只见同一角支撑，长度在原带的 $O(\epsilon)$ 邻域。由 08 调和转移稿 (3)，$J\Phi_\epsilon v$ 也只见相同的二位置盒。严格说，取盒中两点概率在可数分离紧读数中的像，这是紧集，对紧集外的每个柱邻域用 (3) 的光滑乘子消去，因 $J\Phi_\epsilon v$ 是普通向量可得谱支撑。因此能在该向量上交换 $\Phi$ 与 $\Theta$。送 $\epsilon\to0$ 时 $\Phi_\epsilon Jv\to Jv$ 于 $\mathcal V^*$，$\Theta$ 保持该图而 $\Phi$ 从此图送入 $\mathcal V$，得到 (2)。此步正是开段和同段全部重数的用途。

合并 (1)–(2)，在普通空间有
$$
                    K\Phi v=\Phi K v .
$$
左边存在，因为 $\Phi v$ 和 $\Theta\Phi v=\Phi\Theta v$ 均在 $\mathcal D$。由 $K$ 在两槽均可作上述差的向量之间斜对称，得到
$$
            \langle Ku,\Phi v\rangle=-\langle u,\Phi K v\rangle ,
                                                                    \tag{3}
$$
适用于 $u\in\mathcal E$，也适用于 $u=v$。先在质量自旋截断下移 $J$，再用 $\mathcal V^*,\mathcal V$ 解限即可。这个证明不需要从可测块稿的 (7) 取有界变差密度。

## 向量和标量两次取极限

取 $\phi(m)=m^{2n}\chi(\epsilon m)$，令 $\epsilon\downarrow0$。两槽 $v,Kv$ 均为块内的紧支光滑径向函数乘角向量，按有界块稿 (2) 在每个质量幂域。固定 $h$，在 (3) 中对 $u\in\mathcal E$ 完全照[高次矩的向量式 (9)–(11)](block.md#让第一槽随径向幂变化)，将 $d_\Omega,b_{1,\Omega}$ 换成 $hd,h(B_1-Td)$。其中 $T$ 只作用在所给块上，故 $hTd$ 可读为 $T(hd)$。单侧指数衰减与有界角谱给
$$
                              h B_1=T(hd).                          \tag{4}
$$
此式也消去 $hB_1$ 相对于 $\sigma_d$ 的奇异分量。

再取 $u=v$。对实 $h,f$，由 (3)–(4) 及实结构得到所有 $n\ge1$ 的
$$
          \int_0^\infty
         \langle D_0(f h d),H^n(f h d)\rangle\,dx=0,\qquad
                             D_0=\partial_x+T/x .
                                                                    \tag{5}
$$
此处 $H$ 仍取内部的质量平方。若 $a=hd\ne0$，在有界块内还有
$(A-9/4+3T)a=0$，由 08 调和转移稿对角乘子的论证即得，无须全向量 $Td$ 的普通代表。

于是可以直接用 08 [高次质量矩末节](../../20261211-ising-c4-08-even-spectrum/crest/euler.md#若正交余项消失)的有界算子论证。该节只用 (5)、$a$ 的角方程和块上有界性。具体以单位化的 $a$ 代替该稿的单纤维 $d$，实极化得到局部微分恒等式。令 $z=-\kappa_0 n,\ r=\log(1+2/\kappa_0)$，用[有界块稿 (10)](block.md#让第一槽随径向幂变化)内的 $E_n(z)$ 在 (5) 取交换子并乘 $n$，得
$$
       \langle a,e^{-rT}U a\rangle
              =e^{-2r}\langle a,U e^{-rT}a\rangle,\qquad
                         U=A-1/4+T^2 .
$$
实参数恒等式的核为该稿 (4) 最后一行，在 $n\to\infty$ 的等比步长乘积极限下正是
$-\partial_q\big(e^{-2q}e^{-(r-q)T}Ue^{-qT}\big)$ 从零到 $r$ 的积分，差一非零常数。径向微分恒等式只需 $f$ 在任一固定开带内任意取值，故不涉及开轴两端。用 $Ua=2a-3Ta+T^2a$，则 $c(r)=\langle a,e^{-rT}a\rangle$ 解
$$
          c''+3\coth(r)c'+2c=0,\qquad c(0)=1,\quad c'(0)=0.
$$
唯一正则解 $\operatorname{sech}^2(r/2)$ 在 $i\pi$ 处有极点，与 $T$ 有界给的整性矛盾。故每个 $h$ 有 $hd=0$，证得结论。
